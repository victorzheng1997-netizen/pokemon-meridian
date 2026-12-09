"""Parse a "New in Meridian" section body (docs/EMERALD_DIFFERENCES.md) into cards.

Card:    - **Title:** One short line. <!-- art: KIND NAME; glance -->
Details:   - one fact            (indented sub-bullets under a card)
Other lines become a lead-in paragraph, or a subheading when they are a lone **bold** line.
"""

import re

ART_KINDS = {"item", "mon", "trainer", "map"}
_ART = re.compile(r"<!--\s*art:\s*(.*?)\s*-->")
_COMMENT = re.compile(r"\s*<!--.*?-->")
_CARD = re.compile(r"^- (?:\*\*([^*]+?)(?::\*\*|\*\*:)\s*)?(.*)$")
_DETAIL = re.compile(r"^ {2,}- (.*)$")
_SUB = re.compile(r"^\*\*(.+?):?\*\*:?$")


def _art(line):
    match = _ART.search(line)
    if not match:
        return None, False
    parts = [p.strip() for p in match.group(1).split(";")]
    kind, _, name = parts[0].partition(" ")
    if kind not in ART_KINDS or not name.strip():
        raise ValueError(f"bad art tag: {match.group(0)}")
    return {"kind": kind, "name": name.strip()}, "glance" in parts[1:]


def _clean(text):
    return _COMMENT.sub("", text).strip()


def parse_cards(body):
    blocks = []
    for raw in str(body or "").split("\n"):
        if not raw.strip():
            continue
        detail = _DETAIL.match(raw)
        if detail and blocks and blocks[-1]["kind"] == "card":
            blocks[-1]["details"].append(_clean(detail.group(1)))
            continue
        line = raw.strip()
        card = _CARD.match(line)
        if card:
            art, glance = _art(line)
            blocks.append({"kind": "card", "title": (card.group(1) or "").rstrip(":").strip(),
                           "line": _clean(card.group(2)), "art": art, "glance": glance, "details": []})
            continue
        sub = _SUB.match(line)
        blocks.append({"kind": "sub", "text": sub.group(1)} if sub else {"kind": "lead", "text": _clean(line)})
    return blocks
