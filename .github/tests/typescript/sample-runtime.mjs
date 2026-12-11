import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { existsSync, mkdirSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { png, responseFixture } from './fixtures.mjs';

const apps = {
  recipe: { path: '06-text-generation-apps/typescript/recipe-app', calls: 2, responses: true },
  chat: { path: '07-building-chat-applications/typescript/chat-completions-app', calls: 1, responses: true },
  search: { path: '08-building-search-applications/typescript/search-app', calls: 3 },
  image: { path: '09-building-image-applications/typescript/image-generation-app', calls: 1 },
};
const name = process.env.SAMPLE_APP;
const app = apps[name];
const workspace = process.cwd();
const runs = resolve(workspace, '.sample-validation', Object.hasOwn(apps, name ?? '') ? name : 'invalid');
const guard = fileURLToPath(new URL('./transport-guard.cjs', import.meta.url));
const fixtureKey = 'fixture-only-not-a-credential';

function environment(home) {
  const env = {
    PATH: process.env.PATH, HOME: home, CI: 'true', FORCE_COLOR: '0',
    NPM_CONFIG_OFFLINE: 'true', NPM_CONFIG_YES: 'false',
  };
  for (const key of ['SystemRoot', 'ComSpec', 'PATHEXT']) {
    if (process.env[key]) env[key] = process.env[key];
  }
  return env;
}

async function command(executable, args, cwd, env, watcher = false) {
  assert.equal(process.platform, 'linux', 'Runtime process-group checks require the Linux CI runner');
  const child = spawn(executable, args, { cwd, env, detached: true, stdio: ['pipe', 'pipe', 'pipe'] });
  let output = '';
  let timedOut = false;
  let stopped = false;
  const stop = (signal) => { try { process.kill(-child.pid, signal); } catch {} };
  const timer = setTimeout(() => { timedOut = true; stop('SIGKILL'); }, 45000);
  const collect = (data) => {
    output += data.toString();
    if (output.length > 200000) stop('SIGKILL');
    if (watcher && !stopped && /clean exit.*waiting for changes/i.test(output)) {
      stopped = true;
      stop('SIGTERM');
    }
  };
  child.stdout.on('data', collect);
  child.stderr.on('data', collect);
  child.stdin.on('error', () => {});
  child.stdin.end('2\nchocolate\npeanuts\n');
  try {
    const code = await new Promise((resolve, reject) => {
      child.once('error', reject);
      child.once('close', resolve);
    });
    assert.equal(timedOut, false, 'Sample command timed out');
    assert.ok(watcher ? stopped : code === 0, 'Sample command did not finish as expected');
    return output;
  } finally {
    clearTimeout(timer);
    stop('SIGKILL');
  }
}

async function exercise(revision, appDirectory, scenario) {
  const requests = [];
  let serverError = false;
  const failing = scenario === 'provider-error' || scenario === 'followup-error';
  const expectedError = failing || scenario === 'zero-vector' || scenario === 'dimension-error';
  const expectedRequests = scenario === 'provider-error' ? 1 : app.calls;
  const server = createServer(async (req, res) => {
    try {
      let raw = '';
      for await (const chunk of req) {
        raw += chunk;
        if (raw.length > 100000) throw new Error('Fixture request too large');
      }
      const body = JSON.parse(raw);
      requests.push({ method: req.method, url: req.url, body,
        credentialValid: app.responses
          ? req.headers.authorization === `Bearer ${fixtureKey}`
          : req.headers['api-key'] === fixtureKey });
      assert.ok(requests.length <= expectedRequests);
      res.setHeader('content-type', 'application/json');
      if (scenario === 'provider-error' || (scenario === 'followup-error' && requests.length === 2)) {
        res.writeHead(401);
        res.end(JSON.stringify({ error: {
          message: 'Synthetic provider failure', type: 'authentication_error', code: 'invalid_api_key',
        } }));
      } else res.end(JSON.stringify(responseFixture(name, body, requests.length, scenario)));
    } catch {
      serverError = true;
      res.writeHead(400, { 'content-type': 'application/json' });
      res.end(JSON.stringify({ error: { message: 'Invalid fixture request' } }));
    }
  });
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const origin = `http://127.0.0.1:${server.address().port}`;
  const model = name === 'search' ? 'fixture-embedding-deployment' : 'fixture-model-deployment';
  const values = {
    AZURE_OPENAI_ENDPOINT: origin,
    AZURE_OPENAI_API_KEY: fixtureKey,
    AZURE_OPENAI_DEPLOYMENT: model,
    AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT: model,
  };
  const watcher = scenario === 'npm-start';
  const cwd = resolve(runs, revision, scenario);
  mkdirSync(cwd, { recursive: true });
  const env = { ...environment(cwd), NODE_OPTIONS: `--require "${guard}"`,
    SAMPLE_TEST_ORIGIN: origin, SAMPLE_TEST_REQUEST_LIMIT: String(expectedRequests) };
  if (scenario === 'dotenv') {
    writeFileSync(resolve(cwd, '.env'),
      Object.entries(values).map(([key, value]) => `${key}=${value}`).join('\n') + '\n');
  } else Object.assign(env, values);
  const imagePath = resolve(watcher ? appDirectory : cwd, 'generated-image.png');
  rmSync(imagePath, { force: true });
  try {
    const output = watcher
      ? await command('npm', ['start', '--', '--no-colours'], appDirectory, env, true)
      : await command(process.execPath, [resolve(appDirectory, 'dist/main.js')], cwd, env);
    assert.equal(serverError, false, 'Fixture request was malformed');
    assert.equal(requests.length, expectedRequests, 'Unexpected provider request count');
    assert.equal(/encountered an error/i.test(output), expectedError,
      'Provider/sample error output does not match the scenario');
    if (failing) assert.match(output, /Synthetic provider failure/);
    if (scenario === 'zero-vector') assert.match(output, /Magnitude of a vector must be non-zero/);
    if (scenario === 'dimension-error') assert.match(output, /Vector dimensions must match/);
    for (const request of requests) {
      assert.equal(request.method, 'POST');
      assert.equal(request.credentialValid, true, 'Fixture key was not loaded');
      assert.equal(request.body.model, model);
      const url = new URL(request.url, origin);
      if (app.responses) {
        assert.equal(url.pathname, '/openai/v1/responses');
        assert.equal(url.search, '');
        assert.equal(request.body.store, false);
        assert.ok(Array.isArray(request.body.input) && request.body.input.length > 0);
        assert.ok(request.body.input.every((item) =>
          ['system', 'developer', 'user', 'assistant'].includes(item.role) && typeof item.content === 'string'));
        assert.ok(Number.isInteger(request.body.max_output_tokens) && request.body.max_output_tokens > 0);
        for (const key of ['temperature', 'top_p', 'max_tokens']) assert.ok(!(key in request.body));
      } else {
        assert.equal(url.pathname, `/openai/deployments/${model}/${name === 'image' ? 'images/generations' : 'embeddings'}`);
        assert.equal(url.searchParams.get('api-version'), name === 'image' ? '2025-04-01-preview' : '2024-10-21');
      }
    }
    if (!expectedError && name === 'recipe') {
      assert.match(requests[1].body.input[1].content, /Fixture first answer/);
      assert.match(output, /Fixture shopping answer/);
    }
    if (!expectedError && name === 'chat') assert.match(output, /Fixture first answer/);
    if (!expectedError && name === 'search') {
      assert.deepEqual(requests.map((request) => request.body.input), [['A bird'], ['Car'], ['Vehicle']]);
      assert.match(output, /Vehicle.*0\.9701425/);
      assert.match(output, /Parrot.*0\.0000000/);
    }
    if (name === 'image') {
      if (expectedError) assert.equal(existsSync(imagePath), false);
      else {
        assert.equal(requests[0].body.n, 1);
        assert.equal(requests[0].body.size, '1024x1024');
        assert.deepEqual(readFileSync(imagePath), png);
      }
    }
    console.log(`PASS ${name} ${revision} ${scenario}: ${requests.length} fixture request(s).`);
  } finally {
    rmSync(resolve(cwd, '.env'), { force: true });
    rmSync(imagePath, { force: true });
    server.closeAllConnections();
    await new Promise((resolve) => server.close(resolve));
  }
}

async function main() {
  assert.ok(Object.hasOwn(apps, name ?? '') && process.env.SAMPLE_PATH === app.path,
    'Select one of the fixed sample paths');
  assert.equal(Number(process.versions.node.split('.')[0]), 22, 'Use Node 22');
  rmSync(runs, { recursive: true, force: true });
  mkdirSync(runs, { recursive: true });
  for (const revision of ['baseline', 'candidate']) {
    let stage = 'installed SDK';
    try {
      const directory = resolve(workspace, revision, app.path);
      const sdk = JSON.parse(readFileSync(resolve(directory, 'node_modules/openai/package.json'), 'utf8')).version;
      assert.match(sdk, /^\d+\.\d+\.\d+(?:[-+][a-zA-Z0-9.-]+)?$/);
      stage = 'build';
      rmSync(resolve(directory, 'dist'), { recursive: true, force: true });
      await command('npm', ['run', 'build'], directory, environment(runs));
      const entry = resolve(directory, 'dist/main.js');
      assert.ok(statSync(entry).isFile() && statSync(entry).size > 0, 'Build entry is missing or empty');
      await command(process.execPath, ['--check', entry], directory, environment(runs));
      const scenarios = ['success', 'dotenv', 'provider-error'];
      if (name === 'recipe') scenarios.push('followup-error');
      if (name === 'search') scenarios.push('zero-vector', 'dimension-error');
      scenarios.push('npm-start');
      for (const scenario of scenarios) {
        stage = scenario;
        await exercise(revision, directory, scenario);
      }
      console.log(`Validated ${name} ${revision} with OpenAI SDK ${sdk}; no live provider was called.`);
    } catch {
      console.error(`FAIL ${name} ${revision} ${stage}: contract failed; raw child output withheld.`);
      process.exitCode = 1;
    }
  }
}

try {
  await main();
} catch {
  console.error(`FAIL ${Object.hasOwn(apps, name ?? '') ? name : 'sample'}: build, dependency or runtime contract failed; raw child output withheld.`);
  process.exitCode = 1;
} finally {
  rmSync(runs, { recursive: true, force: true });
}
