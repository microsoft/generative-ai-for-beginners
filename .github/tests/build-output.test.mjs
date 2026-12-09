import assert from 'node:assert/strict';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, isAbsolute, relative, resolve, sep } from 'node:path';
import { spawnSync } from 'node:child_process';
import test from 'node:test';

const entries = {
  html: 'dist/index.html',
  javascript: 'dist/main.js',
  next: '.next/BUILD_ID',
};
const kind = process.env.BUILD_KIND;
const entry = process.env.BUILD_ENTRY;
assert.ok(Object.hasOwn(entries, kind), 'BUILD_KIND must be html, javascript or next');
assert.equal(entry, entries[kind], 'BUILD_ENTRY must match the selected build kind');
const entryPath = resolve(entry);
const outputDirectory = dirname(entryPath);

function assertNonemptyFile(path) {
  const stat = statSync(path);
  assert.ok(stat.isFile(), `Expected a file: ${path}`);
  assert.ok(stat.size > 0, `Build output is empty: ${path}`);
}

function hasJavaScript(directory) {
  return readdirSync(directory, { withFileTypes: true }).some((item) => {
    const path = resolve(directory, item.name);
    return item.isDirectory()
      ? hasJavaScript(path)
      : item.isFile() && item.name.endsWith('.js') && statSync(path).size > 0;
  });
}

test('the build regenerated a nonempty entry artifact', () => {
  assertNonemptyFile(entryPath);
});

if (kind === 'html') {
  test('HTML references generated local JavaScript and existing JS/CSS assets', () => {
    const html = readFileSync(entryPath, 'utf8');
    let scripts = 0;
    for (const match of html.matchAll(/<(script|link)\b[^>]*>/gi)) {
      const attribute = match[0].match(/\b(?:src|href)\s*=\s*["']([^"']+)["']/i);
      if (!attribute) continue;
      const url = attribute[1];
      if (/^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(url)) continue;
      const file = decodeURIComponent(url.split(/[?#]/, 1)[0]);
      if (!/\.(?:m?js|css)$/i.test(file)) continue;
      const asset = resolve(outputDirectory, file.replace(/^\/+/, ''));
      const location = relative(outputDirectory, asset);
      assert.ok(
        !isAbsolute(location) && location !== '..' && !location.startsWith(`..${sep}`),
        `Asset escapes the build directory: ${url}`,
      );
      assertNonemptyFile(asset);
      if (match[1].toLowerCase() === 'script' && /\.m?js$/i.test(file)) scripts++;
    }
    assert.ok(scripts > 0, 'HTML must load at least one generated local JavaScript file');
  });
} else if (kind === 'javascript') {
  test('the generated entry parses as JavaScript without executing it', () => {
    const result = spawnSync(process.execPath, ['--check', entryPath], { encoding: 'utf8' });
    assert.ifError(result.error);
    assert.equal(result.status, 0, result.stderr || 'Generated JavaScript failed syntax validation');
  });
} else {
  test('Next.js emitted server and browser JavaScript as well as a build ID', () => {
    assert.ok(readFileSync(entryPath, 'utf8').trim(), 'Next.js build ID is blank');
    for (const directory of ['server', 'static']) {
      const path = resolve(outputDirectory, directory);
      assert.ok(statSync(path).isDirectory(), `Missing Next.js ${directory} directory`);
      assert.ok(hasJavaScript(path), `Missing generated JavaScript in Next.js ${directory}`);
    }
  });
}
