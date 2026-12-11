import OpenAI from "openai";
import * as dotenv from "dotenv";
import * as fs from "fs";

dotenv.config({ quiet: true });

const endpoint = process.env.AZURE_OPENAI_ENDPOINT || '';
const apiKey = process.env.AZURE_OPENAI_API_KEY || '';
// Prefer a separate image deployment; the older variable remains a fallback.
const deployment = process.env.AZURE_OPENAI_IMAGE_DEPLOYMENT ||
  process.env.AZURE_OPENAI_DEPLOYMENT || 'gpt-image-2.5-flare';

const promptImage = "captain with a parrot on his shoulder";

export async function main(): Promise<void> {
  try {
    console.log("== Image Generation App ==");

    const client = new OpenAI({
      baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
      apiKey,
    });

    const imageGenerations = await client.images.generate({
      model: deployment,
      prompt: promptImage,
      n: 1,
      size: "1024x1024",
      quality: "medium",
      output_format: "png",
    });

    if (!imageGenerations.data?.length) {
      throw new Error("Image generation returned no image.");
    }
    for (const image of imageGenerations.data) {
      // gpt-image models return the image as base64 (b64_json), not a URL
      if (!image.b64_json) {
        throw new Error("Image generation returned no image data.");
      }
      const buffer = Buffer.from(image.b64_json, "base64");
      fs.writeFileSync("generated-image.png", buffer);
      console.log("Saved generated-image.png");
    }
  } catch (error) {
    console.log("The sample encountered an error: ", error);
  }
}

main();