import OpenAI from "openai";

// SECURITY: Validate required environment variables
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
// This model supports sampling when reasoning is disabled.
const modelName = process.env["AZURE_INFERENCE_CHAT_MODEL"] || "gpt-6-luna";

export async function main() {

    console.log("== Recipe Recommendation App ==");

    console.log("Number of recipes: (for example: 5): ");
    const numRecipes = "3";

    console.log("List of ingredients: (for example: chicken, potatoes, and carrots): ");
    const ingredients = "chocolate";

    console.log("Filter (for example: vegetarian, vegan, or gluten-free): ");
    const filter = "peanuts";

    const promptText = `Show me ${numRecipes} recipes for a dish with the following ingredients: ${ingredients}. Per recipe, list all the ingredients used, no ${filter}: `;


    // The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
    // which serves OpenAI models as well as models like Llama, Mistral, and Phi.
    const client = new OpenAI({
        apiKey: token,
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
    });

    // Keep reasoning disabled so the exercise measures the effect of temperature.
    const response = await client.chat.completions.create({
        messages: [
            { role: "system", content: "You are a helpful assistant." },
            { role: "user", content: promptText }
        ],
        model: modelName,
        reasoning_effort: "none",
        temperature: 1.0,
        max_completion_tokens: 1000,
        top_p: 1.0
    });

    console.log(response.choices[0].message.content);


    const oldPromptResult = response.choices[0].message.content;

    const promptShoppingList = 'Produce a shopping list, and please do not include the following ingredients that I already have at home: ';

    const newPrompt = `Given ingredients at home: ${ingredients} and these generated recipes: ${oldPromptResult}, ${promptShoppingList}`;

    const shoppingListMessage = await client.chat.completions.create({
        messages: [
            {
                role: 'system',
                content: 'Here is your shopping list:'
            },
            {
                role: 'user',
                content: newPrompt
            },
        ],
        model: modelName,
        reasoning_effort: "none",
    });

    console.log("Shopping list:");
    console.log(shoppingListMessage.choices[0].message.content);
}


main().catch((err) => {
    console.error("The sample encountered an error:", err);
});
