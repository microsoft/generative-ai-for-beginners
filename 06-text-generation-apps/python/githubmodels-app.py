import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
auth_mode = os.getenv("AZURE_INFERENCE_AUTH", "key")
if auth_mode == "entra":
    from azure.identity import AzureCliCredential, get_bearer_token_provider

    token = get_bearer_token_provider(
        AzureCliCredential(), "https://cognitiveservices.azure.com/.default"
    )
elif auth_mode == "key":
    token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
else:
    raise ValueError("AZURE_INFERENCE_AUTH must be 'key' or 'entra'.")

model_name = os.getenv("AZURE_INFERENCE_CHAT_MODEL", "gpt-6-luna")

# Use the resource base URL, not the project endpoint or Foundry Local URL.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"

# make a request using the Responses API
response = client.responses.create(
    input=[
        {
            "role": "system",
            "content": "You are a helpful assistant.",
        },
        {
            "role": "user",
            "content": prompt,
        },
    ],
    model=model_name,
    max_output_tokens=1200,
    reasoning={"effort": "none"},
    store=False,
)

if not response.output_text:
    raise RuntimeError(
        "The model returned no recipe text. Check the response status and token budget."
    )
print(response.output_text)
