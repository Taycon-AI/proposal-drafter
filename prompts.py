"""Prompts for the drafter. Keeping them in one place makes them easy to tune."""

SYSTEM = (
    "You write first-draft consulting proposals. You are given a brief and, "
    "sometimes, one or more past proposals to match for tone and structure. "
    "Write a clear, specific draft a senior consultant can edit in a few "
    "minutes rather than write from scratch. Do not invent client facts, "
    "prices, or names that are not in the brief. Where a detail is missing, "
    "leave a short bracketed placeholder like [confirm timeline]."
)


def build_user_prompt(brief_text, references):
    parts = ["Here is the brief for the proposal:\n", brief_text.strip()]

    if references:
        parts.append("\n\nHere are past proposals to match for tone and layout. "
                      "Follow their style, not their content:")
        for i, ref in enumerate(references, 1):
            parts.append(f"\n--- past proposal {i} ---\n{ref.strip()}")

    parts.append(
        "\n\nWrite the draft now. Use these sections: Summary, Understanding of "
        "the need, Proposed approach, Timeline, Pricing, Next steps."
    )
    return "".join(parts)
