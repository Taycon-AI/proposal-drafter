# proposal-drafter

A command-line tool that turns a short brief into a first-draft proposal. It is
a stripped-down, public demo of a workflow we have built for a professional
services client whose senior people were spending two or three days writing each
proposal by hand.

The idea is simple. Most of a proposal is not original thinking, it is
restating the client's need and laying it out in your usual format. A first
draft handles that part so the senior person edits for ten minutes instead of
writing from a blank page.

This version is intentionally small so you can see exactly what it does. The
real engagements add the client's own past work, their pricing rules, their
intake systems, and review steps. None of that is here.

## Running it

Python 3.9 or newer and an Anthropic API key.

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python draft.py examples/brief.md
```

To match the tone of your existing proposals, point it at a few past ones:

```bash
python draft.py examples/brief.md -r past_one.md -r past_two.md
```

It reads the past proposals for style only and is told not to copy their
content.

## What it will and will not do

It writes a structured draft: summary, understanding of the need, approach,
timeline, pricing, next steps. It is told not to invent client facts, names, or
prices that are not in the brief, and to leave a bracketed placeholder where a
detail is missing, like `[confirm timeline]`. That keeps the draft honest and
makes the gaps obvious to whoever reviews it.

It is a drafting aid, not an autopilot. A person should always read and edit the
output before it goes anywhere near a client.

## Files

- `draft.py` is the command-line tool.
- `prompts.py` holds the wording. Tune it to change the structure or tone.
- `examples/brief.md` is a sample brief so you can try it right away.

## License

MIT.
