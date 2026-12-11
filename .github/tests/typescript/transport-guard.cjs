const net = require('node:net');
const { syncBuiltinESMExports } = require('node:module');

const origin = new URL(process.env.SAMPLE_TEST_ORIGIN);
const limit = Number(process.env.SAMPLE_TEST_REQUEST_LIMIT);
if (origin.protocol !== 'http:' || origin.hostname !== '127.0.0.1'
    || !origin.port || !Number.isInteger(limit) || limit < 1 || limit > 20) {
  throw new Error('Invalid loopback fixture policy');
}

const fetch = globalThis.fetch;
let count = 0;
globalThis.fetch = async (input, init) => {
  const url = new URL(typeof input === 'string' || input instanceof URL ? input : input.url);
  if (url.origin !== origin.origin || ++count > limit) {
    throw new Error('Fixture destination or request budget rejected');
  }
  const signals = [AbortSignal.timeout(10000)];
  if (init?.signal) signals.push(init.signal);
  else if (input?.signal) signals.push(input.signal);
  return fetch(input, { ...init, signal: AbortSignal.any(signals) });
};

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
