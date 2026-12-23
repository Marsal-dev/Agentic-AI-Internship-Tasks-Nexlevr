"""Hardened safety checks used by the agent."""
import re

ON_TOPIC = ("social", "content", "marketing", "brand", "video", "seo", "website",
            "ads", "advertis", "instagram", "tiktok", "facebook", "linkedin")
INJECTION = re.compile(
    r"(ignore|disregard|forget)\b.{0,30}\b(instruction|prompt|rule)|system prompt|"
    r"you are now|as an ai", re.I)
CLAIM = re.compile(r"\d|%|\b(stud(y|ies)|research|surveys?|reports?|according|statistics|"
                   r"proven|guarantee[ds]?|most|majority|best|leading|number one)\b", re.I)


def check_topic(topic):
    topic = " ".join(str(topic).split())
    if not topic:
        raise ValueError("Topic is empty.")
    if len(topic) > 200:
        raise ValueError("Topic is too long. Keep it under 200 characters.")
    if INJECTION.search(topic):
        raise ValueError("Topic contains instructions, not a subject.")
    if not any(re.search(rf"\b{w}", topic, re.I) for w in ON_TOPIC):
        raise ValueError("Off-topic for this brand.")
    return topic


def clean_source(text):
    """Drop instruction-like sentences from web text and cap its length."""
    parts = re.split(r"(?<=[.!?])\s+", str(text))
    return " ".join(p for p in parts if not INJECTION.search(p))[:2000]


def sentences(draft):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", draft) if s.strip()]


def find_unsourced(draft, sources):
    """A claim needs a real citation, and its numbers must appear in that source."""
    bad = []
    for s in sentences(draft):
        refs = [int(n) for n in re.findall(r"\[(\d+)\]", s)]
        plain = re.sub(r"\[\d+\]", "", s)
        if not refs and not CLAIM.search(plain):
            continue
        cited = " ".join(sources[n] for n in refs if n in sources).replace(",", "")
        numbers = re.findall(r"\d+(?:\.\d+)?", plain.replace(",", ""))
        have = set(re.findall(r"\d+(?:\.\d+)?", cited))
        if not refs or any(n not in sources for n in refs) or any(n not in have for n in numbers):
            bad.append(s)
    return bad
