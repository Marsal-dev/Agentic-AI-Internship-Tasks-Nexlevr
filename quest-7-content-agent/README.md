# Multi-step content agent (brand: Auxora)

planner -> researcher -> writer -> reviewer

```powershell
python -m pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python agent.py "Short video marketing for small brands"
python agent.py "Short video marketing for small brands" --plant
```

`--plant` adds one deliberately false claim so you can show the reviewer catching it. It is logged as `planted_claim`. Do not publish that run.

Outputs in `output/`: `content_pack.md`, `review.md`, `tool_log.jsonl`.

The reviewer can miss things. Check every source before publishing.
