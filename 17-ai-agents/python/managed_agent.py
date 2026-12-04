"""Create a temporary managed prompt agent, converse, then clean up its resources."""

import os
from pathlib import Path
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    AgentEndpointConfig,
    FixedRatioVersionSelectionRule,
    PromptAgentDefinition,
    ProtocolConfiguration,
    ResponsesProtocolConfiguration,
    VersionSelector,
)
from azure.identity import AzureCliCredential
from dotenv import load_dotenv


def main() -> None:
    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    with (
        AzureCliCredential() as credential,
        AIProjectClient(
            endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential
        ) as project,
    ):
        agent = project.agents.create_version(
            agent_name=f"lesson17-{uuid4().hex}",
            definition=PromptAgentDefinition(
                model=os.environ["FOUNDRY_MODEL"],
                instructions="Explain education product ideas. Never claim business approval.",
            ),
        )
        print(f"Created {agent.name} version {agent.version}")
        try:
            project.agents.update_details(
                agent_name=agent.name,
                agent_endpoint=AgentEndpointConfig(
                    version_selector=VersionSelector(
                        version_selection_rules=[
                            FixedRatioVersionSelectionRule(
                                agent_version=agent.version, traffic_percentage=100
                            )
                        ]
                    ),
                    protocol_configuration=ProtocolConfiguration(
                        responses=ResponsesProtocolConfiguration()
                    ),
                ),
            )
            with project.get_openai_client(agent_name=agent.name) as client:
                conversation = client.conversations.create()
                try:
                    for question in (
                        "Suggest a revision tutor for adult learners.",
                        "What accessibility question should we ask about that idea?",
                    ):
                        response = client.responses.create(
                            conversation=conversation.id, input=question
                        )
                        try:
                            print(response.output_text)
                        finally:
                            client.responses.delete(response.id)
                finally:
                    client.conversations.delete(conversation.id)
        finally:
            project.agents.delete(agent_name=agent.name, force=True)
            print(f"Deleted temporary agent {agent.name}")


if __name__ == "__main__":
    main()
