"""Call a Foundry model through its project endpoint using Entra ID."""

import os
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv


def main() -> None:
    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    with (
        AzureCliCredential() as credential,
        AIProjectClient(
            endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential
        ) as project,
        project.get_openai_client() as client,
    ):
        response = client.responses.create(
            model=os.environ["FOUNDRY_MODEL"],
            input="Explain what an AI agent is in one sentence.",
            store=False,
        )
        print(response.output_text)


if __name__ == "__main__":
    main()
