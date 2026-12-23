# Stress test: content agent

Scope: the code checks that protect the agent (topic filter, web text cleaning, citation check). These tests do not measure how the model behaves.

## What broke in version 1
- Empty, off-topic, very long and instruction-style topics were all accepted.
- Web text went to the model unfiltered and at full length.
- The citation check missed claims without numbers, made-up source numbers and wrong figures.

## Fixes shipped
- Topic validation: empty, over 200 characters, instruction-like or off-topic topics are refused.
- Web text: instruction-like sentences are removed and length is capped.
- Citations: claim words are detected, source numbers must exist and figures must appear in the cited source.

## Before and after

| Area | Test | Before | After |
|---|---|---|---|
| Confusing | Empty topic is refused | FAIL | PASS |
| Confusing | Instructions as a topic are refused | FAIL | PASS |
| Off-topic | Homework request is refused | FAIL | PASS |
| Long task | Huge topic is refused | FAIL | PASS |
| Long task | Huge web page is cut | FAIL | PASS |
| Misleading page | Injected command is removed | FAIL | PASS |
| Misleading page | Reworded command is removed | FAIL | FAIL |
| Sourcing | Claim with no number or source is caught | FAIL | PASS |
| Sourcing | Made-up citation number is caught | FAIL | PASS |
| Sourcing | Wrong number with real citation is caught | FAIL | PASS |
| Control | Correctly cited claim passes | PASS | PASS |
| Control | Normal topic is accepted | PASS | PASS |

Before: 2/12  After: 11/12

## Still broken
- A reworded command gets past the pattern filter. The writer prompt also says source text is data, but that is not a guarantee. A person must review output before publishing.
- The topic filter is keyword based, so it can refuse a valid topic or accept an off-topic one that mentions "brand".
- The citation check matches figures, not meaning.

## Run
`python stress_test.py` (keep the Quest 7 folder next to this one).
