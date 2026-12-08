"""LIVE CHAT EVAL — 20 real chat turns across spec writing, QA, and code review.

Same shape as the live tier in test_tool_trigger.py: a real model answers, and
every assertion is binary — did the right tool fire (or none at all), with the
right arguments, and did the reply contain what the request pinned down?

The cases live in evals/chat_cases.jsonl so the dataset stays data, not code:

  id             unique slug, also the pytest id
  category       spec | qa | code-review (reporting only, never asserted)
  input          the chat message, exactly as a user would type it
  setup_fact     optional memory seeded before the turn (does the reply use it?)
  expect_tool    tool that must fire, or null for "this turn needs no tool"
  allow_tools    [tools] that may fire anyway on a null case — a memory lookup
                 is a fair reflex when the user names a project the agent knows
  expect_in_args {arg: substring} that must appear in the tool's arguments;
                 a LIST of substrings means "any one of these" (a time can be
                 written "3pm" or "3:00pm" — same fact, different spelling)
  expect_in_reply [substrings] that must ALL appear in the reply, lowercased

Where a case pins its own headings or fields in the input ("Use exactly these
headings: ..."), asserting on them is fair — the request stated the contract.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from evals.helpers import make_waku

CASES = [
    json.loads(line)
    for line in (Path(__file__).resolve().parents[1] / "chat_cases.jsonl").read_text().splitlines()
    if line.strip()
]


def _provider_key_present() -> bool:
    """True when the ACTIVE provider has a key. helpers.HAS_KEY only knows about
    ANTHROPIC_API_KEY; this suite runs on whatever WAKU_PROVIDER points at."""
    from waku.config import load_settings
    from waku.loop.models import PROVIDERS

    settings = load_settings()
    provider = PROVIDERS.get(settings.provider)
    return bool(settings.api_key or (provider and os.getenv(provider.key_env)))


HAS_PROVIDER_KEY = _provider_key_present()


@pytest.mark.skipif(not HAS_PROVIDER_KEY, reason="live chat eval needs the active provider's API key")
@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_chat_case(case, tmp_path):
    app = make_waku(tmp_path / "home")
    if "setup_fact" in case:
        app.memory.facts.add(case["setup_fact"]["subject"], case["setup_fact"]["content"])

    result = app.respond(case["input"])
    fired = [c["tool"] for c in result.tool_calls]

    if case["expect_tool"] is None:
        # a memory lookup is a reasonable reflex when the user names a project —
        # allow_tools says which tools may fire without that counting as a miss
        allowed = set(case.get("allow_tools", []))
        unexpected = [t for t in fired if t not in allowed]
        assert not unexpected, (
            f"expected no tools (allowed: {sorted(allowed) or 'none'}), model called {fired}"
        )
    else:
        assert case["expect_tool"] in fired, f"expected {case['expect_tool']}, model called {fired}"
        args = next(c["args"] for c in result.tool_calls if c["tool"] == case["expect_tool"])
        for key, needle in case.get("expect_in_args", {}).items():
            # a list here means "any of these" — one value, several spellings
            options = needle if isinstance(needle, list) else [needle]
            actual = str(args.get(key, "")).lower()
            assert any(o.lower() in actual for o in options), (
                f"expected one of {options} in args[{key}], got: {args.get(key)}"
            )

    reply = result.reply or ""
    for needle in case.get("expect_in_reply", []):
        assert needle.lower() in reply.lower(), (
            f"expected '{needle}' in reply, got: {reply[:400]}"
        )
