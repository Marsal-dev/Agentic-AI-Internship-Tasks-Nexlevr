# Agent evaluation

10 questions with expected answers for the Quest 1 price agent.

```powershell
python -m pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python evaluate.py
```

`results.csv` holds accuracy, model calls, tokens, estimated cost and time per task.

- Accuracy is a text match, so read the answers and confirm each PASS and FAIL.
- Cost is an estimate at paid-tier prices; the free tier charges nothing.
- Time counts model calls only, not retry waits.
