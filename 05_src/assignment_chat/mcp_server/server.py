#!/usr/bin/env python3
"""
toronto2026_mcp_server.py

MCP server for the Toronto 2026 assistant.

Run from project root with:
    python mcp_server/server.py

Clients connect via SSE on:
    http://localhost:8000/sse
"""

import json
import os
from mcp.server.fastmcp import FastMCP

# --- Helper: resolve paths relative to this file ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_json(filename: str):
    path = os.path.join(BASE_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# --- Create the server ---
mcp = FastMCP(name="Toronto2026 MCP Server")


# --- Tool 1: Get match schedule ---
@mcp.tool()
def get_matches(date: str = None, team: str = None) -> str:
    """
    Returns Toronto 2026 match schedule.
    Optional filters:
      - date: 'YYYY-MM-DD'
      - team: team name substring match
    """
    matches = load_json("matches.json")

    filtered = []
    for m in matches:
        if date and m.get("date") != date:
            continue
        if team and not any(team.lower() in t.lower() for t in m.get("teams", [])):
            continue
        filtered.append(m)

    return json.dumps(filtered, ensure_ascii=False)


# --- Tool 2: Get mobility info ---
@mcp.tool()
def get_mobility_info(match_id: str = None, area: str = None) -> str:
    """
    Returns mobility, closures, and access info.
    Optional filters:
      - match_id: e.g. 'match3'
      - area: substring match on area name
    """
    data = load_json("mobility.json")

    filtered = []
    for entry in data:
        if match_id and entry.get("match_id") != match_id:
            continue
        if area and area.lower() not in entry.get("area", "").lower():
            continue
        filtered.append(entry)

    return json.dumps(filtered, ensure_ascii=False)


# --- Tool 3: Get FAQ answer ---
@mcp.tool()
def get_faq_answer(question: str) -> str:
    """
    Returns an FAQ answer whose stored question contains
    the user's question text (case-insensitive substring).
    """
    faqs = load_json("faq.json")

    q = question.lower().strip()
    for faq in faqs:
        if q in faq.get("question", "").lower():
            return faq.get("answer", "Sorry, I don't have an answer for that.")

    return "Sorry, I don't have an answer for that."


# --- Start the server ---
if __name__ == "__main__":
    # SSE transport: HTTP server on port 8000, clients use /sse
    mcp.run(transport="sse")
