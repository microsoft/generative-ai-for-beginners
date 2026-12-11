import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { runInNewContext } from "node:vm";

test("stateless tool continuation preserves encrypted reasoning", async () => {
    const requests = [];
    const errors = [];
    const reasoning = {
        type: "reasoning",
        id: "rs_fixture",
        summary: [],
        encrypted_content: "fixture-encrypted-reasoning",
    };
    const toolCall = {
        type: "function_call",
        id: "fc_fixture",
        call_id: "call_fixture",
        name: "getHotelInfo",
        arguments: JSON.stringify({ destination: "Miami" }),
    };
    class MockOpenAI {
        responses = {
            create: (request) => {
                requests.push(structuredClone(request));
                assert.equal(request.store, false);
                assert.deepEqual(Array.from(request.include ?? []), ["reasoning.encrypted_content"]);
                assert.ok(requests.length <= 2, "Unexpected extra provider request");
                return Promise.resolve(requests.length === 1
                    ? { output: [reasoning, toolCall] }
                    : { output_text: "Fixture hotel recommendation" });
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
        console: { log() {}, error: (...args) => errors.push(args) },
    }, { timeout: 1000 });

    assert.deepEqual(errors, []);
    assert.equal(requests.length, 2);
    assert.deepEqual(requests[1].input, [
        ...requests[0].input,
        reasoning,
        toolCall,
        {
            type: "function_call_output",
            call_id: toolCall.call_id,
            output: JSON.stringify({ hotelName: "Contoso Suites" }),
        },
    ]);
});
