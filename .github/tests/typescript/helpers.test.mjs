import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { createServer as createHttpsServer } from 'node:https';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { inflateSync } from 'node:zlib';
import test from 'node:test';
import { resolveRefs, validateTarget } from './prepare.mjs';
import { crc32, functionArguments, imageProtocolForSource, loopbackTls, png, responseFixture } from './fixtures.mjs';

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

test('image migration selects v1 while retaining an explicit legacy baseline contract', () => {
  assert.equal(imageProtocolForSource('const client = new OpenAI({});'), 'v1');
  assert.equal(imageProtocolForSource('const client = new AzureOpenAI({});'), 'legacy');
  assert.throws(() => imageProtocolForSource('const client = unknownClient();'), /recognized client/);
  assert.throws(() => imageProtocolForSource('new OpenAI({}); new AzureOpenAI({});'), /recognized client/);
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
      await new Promise((resolve, reject) => {
        require('node:http').get(process.env.SAMPLE_TEST_ORIGIN, (res) => {
          res.resume();
          res.on('end', resolve);
        }).on('error', reject);
      });
      await assert.rejects(fetch(process.env.SAMPLE_TEST_ORIGIN), /budget/);
      assert.throws(() => require('node:http').get(process.env.SAMPLE_TEST_ORIGIN), /budget/);
      await assert.rejects(fetch('https://example.invalid'), /destination/);
      assert.throws(() => require('node:net').connect({host:'192.0.2.1',port:443}), /socket/);
    })().catch(() => { process.exitCode = 1; });
  `;
  try {
    const child = spawn(process.execPath, ['--require', guard, '-e', code], {
      env: { PATH: process.env.PATH, SystemRoot: process.env.SystemRoot ?? '',
        SAMPLE_TEST_ORIGIN: origin, SAMPLE_TEST_REQUEST_LIMIT: '2' },
      stdio: 'ignore', timeout: 15000,
    });

    const exit = await new Promise((resolve, reject) => {
      child.once('error', reject);
      child.once('close', resolve);
    });
    assert.equal(exit, 0);
    assert.equal(requests, 2);
  } finally {
    server.closeAllConnections();
    await new Promise((resolve) => server.close(resolve));
  }
});

test('function fixture exercises valid, malformed and missing-location tool arguments', () => {
  const call = (scenario) => responseFixture('function', { model: 'fixture-model' }, 1, scenario).output[0];
  assert.equal(call('success').type, 'function_call');
  assert.equal(call('success').name, 'findWeather');
  assert.deepEqual(JSON.parse(call('success').arguments), functionArguments);
  assert.throws(() => JSON.parse(call('invalid-function-args').arguments), SyntaxError);
  assert.equal(JSON.parse(call('missing-function-location').arguments).location, undefined);
});

test('HTTPS fetch and native tool requests share origin, budget and deadline guards', { timeout: 25000 }, async () => {
  const directory = mkdtempSync(join(tmpdir(), 'function-fixture-'));
  let server;
  try {
    const tls = loopbackTls(directory);
    const requests = [];
    server = createHttpsServer(tls, (req, res) => {
      requests.push(req.url);
      if (req.url !== '/stall') res.end('fixture');
    });
    await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
    const origin = `https://127.0.0.1:${server.address().port}`;
    const guard = fileURLToPath(new URL('./transport-guard.cjs', import.meta.url));
    const code = `
      const assert = require('node:assert/strict');
      const https = require('node:https');
      const origin = process.env.SAMPLE_TEST_ORIGIN;
      const get = (input) => new Promise((resolve, reject) => {
        https.get(input, (res) => {
          let text = '';
          res.on('data', (chunk) => { text += chunk; });
          res.on('end', () => resolve(text));
        }).on('error', reject);
      });
      (async () => {
        assert.equal(await (await fetch(origin + '/provider')).text(), 'fixture');
        assert.throws(() => https.get('https://example.invalid'), /destination/);
        await assert.rejects(fetch(origin.replace('https:', 'http:')), /destination/);
        assert.equal(await get(origin + '/weather'), 'fixture');
        await assert.rejects(get({ hostname: '127.0.0.1', port: new URL(origin).port,
          path: '/stall' }), { name: 'AbortError' });
        assert.throws(() => https.get(origin), /budget/);
        await assert.rejects(fetch(origin), /budget/);
      })().catch(() => { process.exitCode = 1; });
    `;
    const child = spawn(process.execPath, ['--require', guard, '-e', code], {
      env: { PATH: process.env.PATH, SystemRoot: process.env.SystemRoot ?? '',
        NODE_EXTRA_CA_CERTS: tls.certPath,
        SAMPLE_TEST_ORIGIN: origin, SAMPLE_TEST_REQUEST_LIMIT: '3' },
      stdio: 'ignore', timeout: 18000,
    });
    const exit = await new Promise((resolve, reject) => {
      child.once('error', reject);
      child.once('close', resolve);
    });
    assert.equal(exit, 0);
    assert.deepEqual(requests, ['/provider', '/weather', '/stall']);
  } finally {
    if (server) {
      server.closeAllConnections();
      await new Promise((resolve) => server.close(resolve));
    }
    rmSync(directory, { recursive: true, force: true });
  }
});
