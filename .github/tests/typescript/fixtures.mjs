import { deflateSync } from 'node:zlib';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

export function loopbackTls(directory) {
  const keyPath = resolve(directory, 'fixture-key.pem');
  const certPath = resolve(directory, 'fixture-cert.pem');
  execFileSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-sha256', '-nodes',
    '-days', '1', '-subj', '/CN=127.0.0.1', '-addext', 'subjectAltName=IP:127.0.0.1',
    '-keyout', keyPath, '-out', certPath], {
    stdio: 'ignore', timeout: 10000,
    env: { PATH: process.env.PATH, SystemRoot: process.env.SystemRoot ?? '' },
  });
  return { key: readFileSync(keyPath), cert: readFileSync(certPath), certPath };
}

export const functionArguments = { location: 'New York & NY', unit: 'C' };

export function imageProtocolForSource(source) {
  const v1 = /\bnew\s+OpenAI\s*\(/.test(source);
  const legacy = /\bnew\s+AzureOpenAI\s*\(/.test(source);
  if (v1 === legacy) throw new Error('Image sample must use one recognized client contract');
  return v1 ? 'v1' : 'legacy';
}

export function crc32(bytes) {
  let crc = 0xffffffff;
  for (const byte of bytes) {
    crc ^= byte;
    for (let bit = 0; bit < 8; bit++) crc = (crc >>> 1) ^ ((crc & 1) ? 0xedb88320 : 0);
  }
  return (crc ^ 0xffffffff) >>> 0;
}

function chunk(type, data) {
  const name = Buffer.from(type);
  const length = Buffer.alloc(4);
  length.writeUInt32BE(data.length);
  const checksum = Buffer.alloc(4);
  checksum.writeUInt32BE(crc32(Buffer.concat([name, data])));
  return Buffer.concat([length, name, data, checksum]);
}

const header = Buffer.alloc(13);
header.writeUInt32BE(1, 0);
header.writeUInt32BE(1, 4);
header[8] = 8;
header[9] = 6;
export const png = Buffer.concat([
  Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]),
  chunk('IHDR', header),
  chunk('IDAT', deflateSync(Buffer.from([0, 255, 0, 0, 255]))),
  chunk('IEND', Buffer.alloc(0)),
]);

export function responseFixture(app, body, number, scenario) {
  if (app === 'function') {
    const args = scenario === 'invalid-function-args' ? '{invalid'
      : JSON.stringify(scenario === 'missing-function-location' ? {} : functionArguments);
    return { id: 'resp_fixture_function', object: 'response', status: 'completed',
      created_at: 1, model: body.model,
      output: [{ id: 'fc_fixture', type: 'function_call', status: 'completed',
        call_id: 'call_fixture', name: 'findWeather', arguments: args }] };
  }
  if (app === 'recipe' || app === 'chat') {
    const text = number === 1 ? 'Fixture first answer' : 'Fixture shopping answer';
    return { id: `resp_fixture_${number}`, object: 'response', status: 'completed',
      created_at: 1, model: body.model,
      output: [{ id: 'msg_fixture', type: 'message', role: 'assistant', status: 'completed',
        content: [{ type: 'output_text', text, annotations: [] }] }] };
  }
  if (app === 'image') {
    if (scenario === 'empty-image-data') return { created: 1, data: [] };
    if (scenario === 'missing-image-data') return { created: 1, data: [{}] };
    return { created: 1, data: [{ b64_json: png.toString('base64') }] };
  }
  let vector = body.input[0] === 'A bird' ? [0, 1]
    : body.input[0] === 'Car' ? [1, 0] : [0.8, 0.2];
  if (scenario === 'zero-vector') vector = [0, 0];
  if (scenario === 'dimension-error' && number === 3) vector = [1, 0, 0];
  const embedding = body.encoding_format === 'base64'
    ? Buffer.from(new Float32Array(vector).buffer).toString('base64') : vector;
  return { object: 'list', model: body.model,
    data: [{ object: 'embedding', index: 0, embedding }],
    usage: { prompt_tokens: 2, total_tokens: 2 } };
}
