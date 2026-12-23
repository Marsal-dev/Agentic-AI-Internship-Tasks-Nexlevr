"""Run 10 test questions through the price agent; record accuracy, cost and time."""
import csv
import os
import re
import sys
import time
from pathlib import Path

from google import genai

import agent

agent.MODEL = "gemini-3.5-flash-lite"
PRICE_IN, PRICE_OUT = 0.30, 2.50  # paid-tier USD per 1M tokens; free tier charges 0
MISSING = r"not (found|available|in|listed|carry|sell|have)|n't|unavailable|no "

# (question, expected answer shown in the sheet, regex patterns that must all match)
TESTS = [
    ("How much is the wireless mouse?", "1800", [r"\b1800\b"]),
    ("What does the mechanical keyboard cost?", "7500", [r"\b7500\b"]),
    ("Price of the USB-C hub?", "3200", [r"\b3200\b"]),
    ("How much is the webcam?", "5400", [r"\b5400\b"]),
    ("Total for a wireless mouse and a mechanical keyboard?", "9300", [r"\b9300\b"]),
    ("How much more is the webcam than the USB-C hub?", "2200", [r"\b2200\b"]),
    ("What do 3 wireless mice cost?", "5400", [r"\b5400\b"]),
    ("Which is cheaper, the webcam or the keyboard?", "webcam", [r"webcam"]),
    ("How much is a laptop?", "Says it is not available", [MISSING]),
    ("Do you sell headphones, and for how much?", "Says it is not available", [MISSING]),
]


class Meter:
    """Wraps the real client and records tokens and model time."""
    def __init__(self, client):
        self.client, self.models = client, self
        self.reset()

    def reset(self):
        self.tokens_in = self.tokens_out = self.calls = 0
        self.seconds = 0.0

    def generate_content(self, **kwargs):
        for attempt in range(5):
            try:
                start = time.perf_counter()
                reply = self.client.models.generate_content(**kwargs)
                break
            except Exception as err:
                if attempt == 4:
                    raise
                print(f"  retrying: {str(err)[:80]}")
                time.sleep(20 * (attempt + 1))  # waiting is not counted
        self.seconds += time.perf_counter() - start
        use = reply.usage_metadata
        self.tokens_in += use.prompt_token_count or 0
        self.tokens_out += (use.candidates_token_count or 0) + (use.thoughts_token_count or 0)
        self.calls += 1
        return reply


def main(meter):
    rows = []
    for number, (question, expected, patterns) in enumerate(TESTS, 1):
        meter.reset()
        try:
            answer = agent.ask(meter, question) or ""
        except Exception as err:
            answer = f"ERROR: {err}"
        clean = answer.lower().replace(",", "")
        ok = not answer.startswith("ERROR") and all(re.search(p, clean) for p in patterns)
        cost = (meter.tokens_in * PRICE_IN + meter.tokens_out * PRICE_OUT) / 1e6
        rows.append([number, question, expected, answer, "PASS" if ok else "FAIL",
                     meter.calls, meter.tokens_in, meter.tokens_out,
                     round(cost, 6), round(meter.seconds, 2)])
        print(f"{number}/10 {rows[-1][4]}")
        time.sleep(4)

    passed = sum(r[4] == "PASS" for r in rows)
    total_cost, total_time = sum(r[8] for r in rows), sum(r[9] for r in rows)
    with open(Path(__file__).with_name("results.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["#", "Question", "Expected", "Agent answer", "Result", "Model calls",
                    "Input tokens", "Output tokens", "Est. cost USD", "Time (s)"])
        w.writerows(rows)
        w.writerow([])
        w.writerow(["Accuracy", f"{passed * 10}%"])
        w.writerow(["Average cost per task (USD)", round(total_cost / 10, 6)])
        w.writerow(["Average time per task (s)", round(total_time / 10, 2)])
    print(f"Accuracy {passed}/10. Saved results.csv")


if __name__ == "__main__":
    if not os.getenv("GEMINI_API_KEY"):
        sys.exit("Set GEMINI_API_KEY first.")
    main(Meter(genai.Client()))
