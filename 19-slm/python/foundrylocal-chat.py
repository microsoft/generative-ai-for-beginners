"""A cached-model text diagnostic, not approval of a model's support lifecycle."""

import argparse
import json
import shutil
import subprocess

from openai import OpenAI


def main(model_alias: str) -> None:
    executable = shutil.which("foundry")
    if executable is None:
        raise RuntimeError(
            "Install Foundry Local and make its 'foundry' command available on PATH."
        )
    status = json.loads(
        subprocess.check_output(  # noqa: S603 - fixed read-only command, without a shell.
            [executable, "server", "status", "--output", "json"], text=True, timeout=30
        )
    )
    if not status["running"] or status["state"] != "ready":
        raise RuntimeError("Start Foundry Local with 'foundry server start', then try again.")

    model = json.loads(
        subprocess.check_output(  # noqa: S603 - alias is an argument, not a shell command.
            [executable, "model", "info", model_alias, "--output", "json"], text=True, timeout=30
        )
    )["model"]
    if not model["cached"]:
        raise RuntimeError(
            "The selected model is not cached. Review its licence, size and hardware "
            "requirements before downloading it explicitly with 'foundry model download'."
        )

    # The CLI assigns the port; never reuse a port from a previous session.
    with OpenAI(
        base_url=f"{status['webUrls'][0].rstrip('/')}/v1/",
        api_key="local-placeholder",
        timeout=120,
        max_retries=0,
    ) as client:
        response = client.chat.completions.create(
            model=model["id"],
            messages=[
                {
                    "role": "user",
                    "content": "Explain what a small language model is in one short sentence.",
                }
            ],
            max_tokens=128,
            temperature=0,
        )
    text = response.choices[0].message.content
    if not text or not text.strip():
        raise RuntimeError("Foundry Local returned no text; inspect the model and server status.")
    print(text)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", help="A cached text-model alias from 'foundry model list'.")
    main(parser.parse_args().model)
