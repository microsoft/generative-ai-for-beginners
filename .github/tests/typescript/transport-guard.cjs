const net = require('node:net');
const http = require('node:http');
const https = require('node:https');
const { syncBuiltinESMExports } = require('node:module');
const { urlToHttpOptions } = require('node:url');

const origin = new URL(process.env.SAMPLE_TEST_ORIGIN);
const limit = Number(process.env.SAMPLE_TEST_REQUEST_LIMIT);
if (!['http:', 'https:'].includes(origin.protocol) || origin.hostname !== '127.0.0.1'
    || !origin.port || !Number.isInteger(limit) || limit < 1 || limit > 20) {
  throw new Error('Invalid loopback fixture policy');
}

const fetch = globalThis.fetch;
let count = 0;
function checkDestination(url) {
  if (url.origin !== origin.origin || ++count > limit) {
    throw new Error('Fixture destination or request budget rejected');
  }
}
globalThis.fetch = async (input, init) => {
  const url = new URL(typeof input === 'string' || input instanceof URL ? input : input.url);
  checkDestination(url);
  const signals = [AbortSignal.timeout(10000)];
  if (init?.signal) signals.push(init.signal);
  else if (input?.signal) signals.push(input.signal);
  return fetch(input, { ...init, signal: AbortSignal.any(signals) });
};

// Axios uses native requests, so share the fetch budget and deadline with them.
for (const [transport, protocol] of [[http, 'http:'], [https, 'https:']]) {
  const request = transport.request;
  transport.request = function (input, options, callback) {
    if (typeof options === 'function') { callback = options; options = undefined; }
    const values = { ...(typeof input === 'string' || input instanceof URL
      ? urlToHttpOptions(new URL(input)) : input), ...options };
    const scheme = values.protocol ?? protocol;
    const port = values.port || (scheme === 'https:' ? 443 : 80);
    checkDestination(new URL(`${scheme}//${values.hostname ?? values.host ?? 'localhost'}:${port}`));
    const signals = [AbortSignal.timeout(10000)];
    if (values.signal) signals.push(values.signal);
    return request.call(this, { ...values, signal: AbortSignal.any(signals) }, callback);
  };
  transport.get = function (...args) {
    const result = transport.request(...args);
    result.end();
    return result;
  };
}

const connect = net.Socket.prototype.connect;
net.Socket.prototype.connect = function (...args) {
  let options = Array.isArray(args[0]) ? args[0][0] : args[0];
  if (typeof options === 'number') options = { port: options, host: args[1] };
  const host = options?.hostname ?? options?.host;
  if (options?.path || host !== '127.0.0.1' || Number(options?.port) !== Number(origin.port)) {
    throw new Error('Non-fixture socket rejected');
  }
  return connect.apply(this, args);
};
syncBuiltinESMExports();
