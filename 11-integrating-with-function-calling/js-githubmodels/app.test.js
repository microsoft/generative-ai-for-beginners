import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { runInNewContext } from "node:vm";

const reasoning = {
    type: "reasoning",
    id: "rs_fixture",
    summary: [],
    encrypted_content: "fixture-encrypted-reasoning",
};
const hotelCall = {
    type: "function_call",
    id: "fc_fixture",
    call_id: "call_fixture",
    name: "getHotelInfo",
    arguments: JSON.stringify({ destination: "Miami" }),
};

async function runSample(firstResponse) {
    const requests = [];
    const errors = [];
    const logs = [];
    class MockOpenAI {
        responses = {
            create: (request) => {
                requests.push(structuredClone(request));
                assert.equal(request.store, false);
                assert.deepEqual(Array.from(request.include ?? []), ["reasoning.encrypted_content"]);
                assert.ok(requests.length <= 2, "Unexpected extra provider request");
                return Promise.resolve(requests.length === 1
                    ? firstResponse
                    : { output_text: "Travel details" });
            },
        };
    }

    // Replace only module bindings; execute the sample itself with a fake SDK and no network.
    const source = readFileSync(new URL("./app.js", import.meta.url), "utf8")
        .replace('import OpenAI from "openai";', "")
        .replace("export async function main()", "async function main()");
    await runInNewContext(source, {
        OpenAI: MockOpenAI,
        process: { env: {
            AZURE_INFERENCE_CREDENTIAL: "fixture-only-not-a-credential",
            AZURE_INFERENCE_ENDPOINT: "https://provider.example",
        } },
        console: { log: (line) => logs.push(line), error: (...args) => errors.push(args) },
    }, { timeout: 1000 });

    assert.deepEqual(errors, []);
    return { requests, logs };
}

test("stateless tool continuation preserves encrypted reasoning", async () => {
    const { requests } = await runSample({ output: [reasoning, hotelCall] });
    assert.equal(requests.length, 2);
    assert.deepEqual(requests[1].input, [
        ...requests[0].input,
        reasoning,
        hotelCall,
        {
            type: "function_call_output",
            call_id: hotelCall.call_id,
            output: JSON.stringify({ hotelName: "Contoso Suites" }),
        },
    ]);
});

test("a clarification is printed without another request", async () => {
    const question = "Where are you flying from?";
    const message = { type: "message", content: [{ type: "output_text", text: question }] };
    const { requests, logs } = await runSample({ output: [reasoning, message], output_text: question });

    assert.equal(requests.length, 1);
    assert.deepEqual(logs, [`Model response = ${question}`]);
});

test("flight and hotel calls return both results in one continuation", async () => {
    const flightCall = {
        type: "function_call",
        id: "fc_flight",
        call_id: "call_flight",
        name: "getFlightInfo",
        arguments: JSON.stringify({ originCity: "Seattle", destinationCity: "Miami" }),
    };
    const output = [reasoning, flightCall, hotelCall];
    const { requests, logs } = await runSample({ output });

    assert.equal(requests.length, 2);
    const input = requests[1].input;
    assert.deepEqual(input.slice(0, -2), [...requests[0].input, ...output]);
    const [flight, hotel] = input.slice(-2);
    assert.equal(flight.type, "function_call_output");
    assert.equal(flight.call_id, flightCall.call_id);
    assert.equal(JSON.parse(flight.output).flight_number, "DL123");
    assert.equal(hotel.type, "function_call_output");
    assert.equal(hotel.call_id, hotelCall.call_id);
    assert.equal(JSON.parse(hotel.output).hotelName, "Contoso Suites");
    assert.equal(requests[1].tool_choice, "none");
    assert.equal(logs.at(-1), "Model response = Travel details");
});
