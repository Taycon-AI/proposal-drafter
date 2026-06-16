"""Draft a proposal from a brief.

Usage:
    python draft.py examples/brief.md
    python draft.py examples/brief.md -r past_one.md -r past_two.md

This is a demo of the kind of workflow we deploy for clients: take the intake
brief, pull in past work for tone, and produce a first draft so the senior
person edits instead of starting from a blank page.
"""

import argparse
import os
import pathlib
import sys

import anthropic

from prompts import SYSTEM, build_user_prompt

MODEL = os.environ.get("TAYCON_MODEL", "claude-sonnet-4-6")


def draft(brief_text, references):
    client = anthropic.Anthropic()
    message = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        system=SYSTEM,
        messages=[{"role": "user", "content": build_user_prompt(brief_text, references)}],
    )
    return "".join(b.text for b in message.content if b.type == "text").strip()


def main():
    parser = argparse.ArgumentParser(description="Draft a proposal from a brief.")
    parser.add_argument("brief", help="Path to a markdown or text brief.")
    parser.add_argument(
        "-r",
        "--reference",
        action="append",
        default=[],
        help="Path to a past proposal to match for tone. Can be used more than once.",
    )
    args = parser.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("Set ANTHROPIC_API_KEY first. See .env.example.")

    brief_text = pathlib.Path(args.brief).read_text()
    references = [pathlib.Path(p).read_text() for p in args.reference]
    print(draft(brief_text, references))


if __name__ == "__main__":
    main()
