"""First version of the safety checks. Kept for the before/after tests."""
import re


def check_topic(topic):
    return topic


def clean_source(text):
    return text


def find_unsourced(draft, sources):
    """Flags only sentences that contain a number and no [n] marker."""
    return [s for s in re.split(r"(?<=[.!?])\s+|\n+", draft)
            if re.search(r"\d", s) and not re.search(r"\[\d+\]", s)]
