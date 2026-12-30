import OpenAI from "openai";

// Get these from your Microsoft Foundry project's "Overview" page
// (GitHub Models was retired at the end of July 2026 - see https://ai.azure.com/catalog/models)
const token = process.env["AZURE_INFERENCE_CREDENTIAL"];
if (!token) {
    throw new Error("AZURE_INFERENCE_CREDENTIAL environment variable is required. Please set it before running this application.");
}
const endpoint = process.env["AZURE_INFERENCE_ENDPOINT"];
if (!endpoint) {
    throw new Error("AZURE_INFERENCE_ENDPOINT environment variable is required. Please set it before running this application.");
}

/* Because Microsoft Foundry serves many models through the same OpenAI-compatible
   /openai/v1/ endpoint, you can easily experiment with different models
   by modifying the value of `modelName` in the code below. For this code sample
   you need a model supporting tools. The following compatible models are
   catalog examples, not six-month recommendations. Mistral generation remains
   blocked in the course provider lifecycle review:

   OpenAI: gpt-6-luna
   Mistral AI: Mistral-Large-3, mistral-small-2503 (see lesson 20)

   This sample uses the Responses API, which is the recommended API for OpenAI models.
   For non-OpenAI models, use `client.chat.completions.create(...)` with
   `{ type: "function", function: { name, description, parameters } }` tools instead. */
const modelName = "gpt-6-luna";

function getFlightInfo({ originCity, destinationCity }) {
    if (originCity === "Seattle" && destinationCity === "Miami") {
        return JSON.stringify({
            airline: "Delta",
            flight_number: "DL123",
            flight_date: "May 7th, 2024",
            flight_time: "10:00AM"
        });
    }
    return JSON.stringify({ error: "No flights found between the cities" });
}

function getHotelInfo({ destination }) {
    if ( destination === "Miami") {
        return JSON.stringify({
            hotelName: "Contoso Suites"
        });
    }
    return JSON.stringify({ error: "No available hotels found in this city" });
}

const namesToFunctions = {
    getFlightInfo: (data) =>
        getFlightInfo(data),
    getHotelInfo: (data) =>
        getHotelInfo(data)
};

export async function main() {

    // Responses API tools use a flat schema: { type, name, description, parameters }
    const tool = {
        type: "function",
        name: "getFlightInfo",
        description: "Returns information about the next flight between two cities." +
            "This includes the name of the airline, flight number and the date and time" +
            "of the next flight",
        parameters: {
            "type": "object",
            "properties": {
                "originCity": {
                    "type": "string",
                    "description": "The name of the city where the flight originates",
                },
                "destinationCity": {
                    "type": "string",
                    "description": "The flight destination city",
                },
            },
            "required": [
                "originCity",
                "destinationCity"
            ],
        },
    };

    const hotels = {
        type: "function",
        name: "getHotelInfo",
        description: "Returns information about the hotel of the destination city.",
        parameters: {
            "type": "object",
            "properties": {
                "destination": {
                    "type": "string",
                    "description": "The city that the traveller would like to stay",
                },
            },
            "required": [
                "destination"
            ],
        },
    };

    // The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint.
    const client = new OpenAI({
        apiKey: token,
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
    });

    const input = [
        { role: "system", content: "You are an assistant that helps users find flight and hotel information." },
        { role: "user", content: "I'm interested in going to Miami and staying in a hotel." },
        // { role: "user", content: "I'm interested in going to Seattle. Are there flights to Denver?" },
    ];

    // The SDK throws on non-2xx responses, so no manual status check is needed.
    const response = await client.responses.create({
        input: input,
        tools: [tool, hotels],
        model: modelName,
        store: false,
        include: ["reasoning.encrypted_content"],
    });

    const toolCalls = response.output.filter((item) => item.type === "function_call");
    if (toolCalls.length === 0) {
        // The model may answer directly or ask for a departure city.
        console.log(`Model response = ${response.output_text}`);
        return;
    }

    // Replay the complete turn once, including any encrypted reasoning.
    input.push(...response.output);
    for (const toolCall of toolCalls) {
        // SECURITY: Validate function name exists in allowed functions map
        const functionName = toolCall.name;
        if (!Object.prototype.hasOwnProperty.call(namesToFunctions, functionName)) {
            throw new Error(`Unknown function requested: ${functionName}. Only allowed functions are: ${Object.keys(namesToFunctions).join(', ')}`);
        }

        // SECURITY: Safely parse JSON with error handling
        let functionArgs;
        try {
            functionArgs = JSON.parse(toolCall.arguments);
        } catch (parseError) {
            throw new Error(`Failed to parse function arguments: ${parseError.message}`);
        }

        // Log function call (avoid logging sensitive data in production)
        console.log(`Calling function \`${functionName}\` with arguments ${toolCall.arguments}`);

        const callableFunc = namesToFunctions[functionName];
        const functionReturn = callableFunc(functionArgs);
        console.log(`Function returned = ${functionReturn}`);
        input.push({
            type: "function_call_output",
            call_id: toolCall.call_id,
            output: functionReturn,
        });
    }

    // Ask for a final answer using all the results, without starting another tool round.
    const answer = await client.responses.create({
        input: input,
        tools: [tool, hotels],
        tool_choice: "none",
        model: modelName,
        store: false,
        include: ["reasoning.encrypted_content"],
    });
    console.log(`Model response = ${answer.output_text}`);
}

main().catch((err) => {
    console.error("The sample encountered an error:", err);
});
