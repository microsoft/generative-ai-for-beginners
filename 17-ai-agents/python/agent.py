"""A read-only teaching agent with a persisted conversation."""

import asyncio
import json
import os
from pathlib import Path

from agent_framework import Agent, AgentSession, tool
from agent_framework.foundry import FoundryChatClient
from agent_framework.observability import configure_otel_providers
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

LESSON_DIR = Path(__file__).resolve().parents[1]


@tool(approval_mode="never_require")
def get_course_policy(topic: str) -> str:
    """Look up a fictional course policy: assessment or accessibility."""
    policies = {
        "assessment": "Demo policy: learners may retry each practice quiz twice.",
        "accessibility": "Demo policy: every recorded lesson must have captions.",
    }
    if topic not in policies:
        raise ValueError("Choose assessment or accessibility.")
    return policies[topic]


async def main() -> None:
    load_dotenv(LESSON_DIR / ".env")
    configure_otel_providers()
    state_path = LESSON_DIR / ".state" / "python-session.json"

    with AzureCliCredential() as credential:
        async with (
            FoundryChatClient(
                project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
                model=os.environ["FOUNDRY_MODEL"],
                credential=credential,
            ) as client,
            Agent(
                client=client,
                name="CourseAssistant",
                instructions=(
                    "You explain fictional course policies. Use the policy tool "
                    "for policy questions. Never present demo policies as real."
                ),
                tools=[get_course_policy],
            ) as agent,
        ):
            session = (
                AgentSession.from_dict(
                    json.loads(state_path.read_text(encoding="utf-8"))
                )
                if state_path.exists()
                else agent.create_session()
            )
            print(
                await agent.run("What is our demo assessment policy?", session=session)
            )
            state_path.parent.mkdir(exist_ok=True)
            state_path.write_text(json.dumps(session.to_dict()), encoding="utf-8")

            resumed = AgentSession.from_dict(
                json.loads(state_path.read_text(encoding="utf-8"))
            )
            print(
                await agent.run(
                    "How many retries did you just mention?", session=resumed
                )
            )
            state_path.write_text(json.dumps(resumed.to_dict()), encoding="utf-8")


if __name__ == "__main__":
    asyncio.run(main())
