import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { inflateSync } from 'node:zlib';
import test from 'node:test';
import { resolveRefs, validateTarget } from './prepare.mjs';
import { crc32, png, responseFixture } from './fixtures.mjs';

test('dispatch inputs reject shell fragments, non-integers and stale heads', () => {
  for (const value of ['0', '-1', '1.5', ' 1', '1; echo unsafe', '1\n2', '9007199254740992']) {
    assert.throws(() => validateTarget(value));
  }
  assert.throws(() => validateTarget('12', 'main'));
  const a = 'a'.repeat(40);
  const b = 'b'.repeat(40);
  assert.deepEqual(validateTarget('12', b.toUpperCase()), { number: '12', expected: b });
  const refs = `${a}\trefs/heads/main\n${b}\trefs/pull/12/head\n`;
  assert.deepEqual(resolveRefs(refs, 'main', '12', b), { base: a, head: b });
  assert.throws(() => resolveRefs(refs, 'main', '12', a));
  assert.throws(() => resolveRefs(refs, 'main', '13', ''));
});

test('image and embedding fixtures have valid transport encodings', () => {
  assert.deepEqual(png.subarray(0, 8), Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]));
  const types = [];
  for (let offset = 8; offset < png.length;) {
    const length = png.readUInt32BE(offset);
    const end = offset + 8 + length;
    const type = png.toString('ascii', offset + 4, offset + 8);
    types.push(type);
    assert.equal(crc32(png.subarray(offset + 4, end)), png.readUInt32BE(end));
    if (type === 'IHDR') {
      assert.equal(png.readUInt32BE(offset + 8), 1);
      assert.equal(png.readUInt32BE(offset + 12), 1);
    }
    if (type === 'IDAT') assert.deepEqual(inflateSync(png.subarray(offset + 8, end)),
      Buffer.from([0, 255, 0, 0, 255]));
    offset = end + 4;
  }
  assert.deepEqual(types, ['IHDR', 'IDAT', 'IEND']);
  const fixture = responseFixture('search', { input: ['Car'], encoding_format: 'base64' }, 1, 'success');
  assert.deepEqual([...new Float32Array(Uint8Array.from(Buffer.from(fixture.data[0].embedding, 'base64')).buffer)],
    [1, 0]);
});

test('provider transport permits only the fixture origin and bounded requests', async () => {
  let requests = 0;
  const server = createServer((req, res) => { requests++; res.end('fixture'); });
  await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
  const origin = `http://127.0.0.1:${server.address().port}`;
  const guard = fileURLToPath(new URL('./transport-guard.cjs', import.meta.url));
  const code = `
    const assert = require('node:assert/strict');
    (async () => {
      assert.equal(await (await fetch(process.env.SAMPLE_TEST_ORIGIN)).text(), 'fixture');
      await assert.rejects(fetch(process.env.SAMPLE_TEST_ORIGIN), /budget/);
      await assert.rejects(fetch('https://example.invalid'), /destination/);
      assert.throws(() => require('node:net').connect({host:'192.0.2.1',port:443}), /socket/);
    })().catch(() => { process.exitCode = 1; });
  `;
  try {
    const child = spawn(process.execPath, ['--require', guard, '-e', code], {
      env: { PATH: process.env.PATH, SystemRoot: process.env.SystemRoot ?? '',
        SAMPLE_TEST_ORIGIN: origin, SAMPLE_TEST_REQUEST_LIMIT: '1' },
      stdio: 'ignore', timeout: 15000,
    });
    const exit = await new Promise((resolve, reject) => {
      child.once('error', reject);
      child.once('close', resolve);
    });
    assert.equal(exit, 0);
    assert.equal(requests, 1);
  } finally {
    server.closeAllConnections();
    await new Promise((resolve) => server.close(resolve));
  }
});
