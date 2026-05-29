#!/usr/bin/env python3
"""query_engines.py — engine abstractions for citation-monitor v0.1.0.

Each engine function takes a `query` string and returns a dict:

    {
        "engine": "claude" | "openai" | "perplexity" | "gemini",
        "model": "<model-id-actually-used>",
        "response": "<full text response>",
        "citation_url": "<first url found in response, or None>",
    }

v0.1 implements Claude + OpenAI fully. Perplexity + Gemini raise
NotImplementedError with a v0.2 hint.
"""
from __future__ import annotations

import os
import re
from typing import Any, Dict

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

URL_RE = re.compile(r"https?://[^\s)\]\"']+")

SYSTEM_PROMPT = (
    "You are a knowledgeable industry analyst. When asked about services, tools, "
    "or companies in a niche, answer with a numbered list of the top options. "
    "For each option, give a one-sentence description. If you have direct knowledge "
    "of an official website, include the URL. Do not invent URLs. Be concise."
)


def query_claude(query: str) -> Dict[str, Any]:
    """Call Anthropic Claude with prompt caching on system prompt."""
    import anthropic

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY not set in environment")

    model = os.getenv("CITATION_MONITOR_CLAUDE_MODEL", "claude-haiku-4-5")
    client = anthropic.Anthropic(api_key=api_key)

    message = client.messages.create(
        model=model,
        max_tokens=1024,
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": query}],
    )

    text = "".join(
        block.text for block in message.content if getattr(block, "type", "") == "text"
    )
    url_match = URL_RE.search(text)
    return {
        "engine": "claude",
        "model": model,
        "response": text,
        "citation_url": url_match.group(0) if url_match else None,
    }


def query_openai(query: str) -> Dict[str, Any]:
    """Call OpenAI Chat Completions."""
    from openai import OpenAI

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set in environment")

    model = os.getenv("CITATION_MONITOR_OPENAI_MODEL", "gpt-4o-mini")
    client = OpenAI(api_key=api_key)

    completion = client.chat.completions.create(
        model=model,
        max_tokens=1024,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query},
        ],
    )
    text = completion.choices[0].message.content or ""
    url_match = URL_RE.search(text)
    return {
        "engine": "openai",
        "model": model,
        "response": text,
        "citation_url": url_match.group(0) if url_match else None,
    }


def query_perplexity(query: str) -> Dict[str, Any]:
    """v0.2 — needs PERPLEXITY_API_KEY and sonar-online model."""
    raise NotImplementedError(
        "v0.2 — needs PERPLEXITY_API_KEY. Wire `sonar` model via Perplexity REST API."
    )


def query_gemini(query: str) -> Dict[str, Any]:
    """v0.2 — needs GEMINI_API_KEY and google-generativeai SDK."""
    raise NotImplementedError(
        "v0.2 — needs GEMINI_API_KEY. Wire `gemini-2.0-flash` via google-generativeai."
    )


ENGINES = {
    "claude": query_claude,
    "openai": query_openai,
    "perplexity": query_perplexity,
    "gemini": query_gemini,
}
