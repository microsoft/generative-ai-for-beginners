import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { appendFileSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

function git(args, cwd = process.cwd()) {
  return execFileSync('git', args, {
    cwd, encoding: 'utf8', timeout: 120000, stdio: ['ignore', 'pipe', 'pipe'],
  }).trim();
}

export function validateTarget(number, expected = '') {
  const text = String(number ?? '');
  assert.ok(/^[1-9]\d*$/.test(text) && Number.isSafeInteger(Number(text)), 'Use a positive PR integer');
  assert.ok(expected === '' || /^[a-f0-9]{40}$/i.test(expected), 'Expected head must be a full SHA');
  return { number: text, expected: expected.toLowerCase() };
}

export function resolveRefs(output, branch, number, expected) {
  const refs = new Map(output.split(/\r?\n/).filter(Boolean).map((line) => {
    const [sha, ref] = line.split(/\s+/);
    assert.match(sha, /^[a-f0-9]{40}$/);
    return [ref, sha];
  }));
  const base = refs.get(`refs/heads/${branch}`);
  const head = refs.get(`refs/pull/${number}/head`);
  assert.ok(base && head, 'Default branch or repository PR ref was not found');
  assert.ok(!expected || head === expected, 'PR head changed; run again with the current head');
  return { base, head };
}

function repository() {
  const name = process.env.GITHUB_REPOSITORY ?? '';
  assert.match(name, /^[a-zA-Z0-9_.-]+\/[a-zA-Z0-9_.-]+$/);
  assert.equal(process.env.GITHUB_SERVER_URL, 'https://github.com');
  return `https://github.com/${name}.git`;
}

function resolveTarget() {
  const event = JSON.parse(readFileSync(process.env.GITHUB_EVENT_PATH, 'utf8'));
  assert.equal(event.repository.full_name, process.env.GITHUB_REPOSITORY);
  const manual = process.env.GITHUB_EVENT_NAME === 'workflow_dispatch';
  assert.ok(manual || process.env.GITHUB_EVENT_NAME === 'pull_request', 'Unsupported event');
  if (!manual) assert.equal(event.pull_request.base.repo.full_name, process.env.GITHUB_REPOSITORY);
  const target = validateTarget(
    manual ? process.env.DISPATCH_TARGET_PR : event.number,
    manual ? (process.env.DISPATCH_EXPECTED_HEAD_SHA ?? '') : event.pull_request.head.sha,
  );
  const branch = event.repository.default_branch;
  assert.equal(typeof branch, 'string');
  git(['check-ref-format', '--branch', branch]);
  if (manual) {
    assert.equal(process.env.GITHUB_REF, `refs/heads/${branch}`, 'Dispatch from the default branch');
  }
  const output = git(['ls-remote', '--refs', repository(),
    `refs/heads/${branch}`, `refs/pull/${target.number}/head`]);
  const refs = resolveRefs(output, branch, target.number, target.expected);
  appendFileSync(process.env.GITHUB_OUTPUT, `base_sha=${refs.base}\nhead_sha=${refs.head}\n`);
  console.log(`Resolved baseline ${refs.base} and head ${refs.head}; no PR text is executed.`);
}

function mergeTarget(directory) {
  const cwd = resolve(directory);
  const base = process.env.VALIDATION_BASE_SHA ?? '';
  const head = process.env.VALIDATION_HEAD_SHA ?? '';
  assert.match(base, /^[a-f0-9]{40}$/);
  assert.match(head, /^[a-f0-9]{40}$/);
  assert.equal(git(['rev-parse', 'HEAD'], cwd), base, 'Candidate must start from the resolved baseline');
  try {
    git(['merge-base', base, head], cwd);
  } catch {
    git(['fetch', '--no-tags', '--filter=tree:0', '--depth=200', repository(), base, head], cwd);
    try {
      git(['merge-base', base, head], cwd);
    } catch {
      git(['fetch', '--no-tags', '--filter=tree:0', '--deepen=800', repository(), base, head], cwd);
      git(['merge-base', base, head], cwd);
    }
  }
  git(['-c', 'user.name=CI validation', '-c', 'user.email=ci@example.invalid',
    'merge', '--no-commit', '--no-ff', head], cwd);
  assert.equal(git(['rev-parse', 'HEAD'], cwd), base, 'Validation must not create a commit');
  const tree = git(['write-tree'], cwd);
  assert.match(tree, /^[a-f0-9]{40}$/);
  console.log(`Clean merge candidate tree ${tree}, baseline ${base}, head ${head}.`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  try {
    if (process.argv[2] === 'resolve') resolveTarget();
    else {
      assert.equal(process.argv[2], 'merge');
      assert.equal(process.argv[3], 'candidate');
      mergeTarget(process.argv[3]);
    }
  } catch (error) {
    const message = error instanceof Error ? error.message : 'Unknown error';
    const safeMessage = message.replace(/https:\/\/[^@\s]+@/g, 'https://[REDACTED]@').slice(0, 240);
    console.error(`Revision preparation failed (${process.argv[2]}): ${safeMessage}`);
    process.exitCode = 1;
  }
}
