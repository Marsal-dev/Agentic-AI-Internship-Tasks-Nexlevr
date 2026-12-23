# Daily trends digest agent (tech)

Reads 5 RSS feeds (TechCrunch, The Verge, Ars Technica, Wired, Engadget) and writes a 5-bullet digest with source links and post ideas to `digests/`.

## How it works
1. Fetch recent stories from each feed (last 48 hours).
2. Gemini (free tier) picks 5 and writes a summary and post idea for each.
3. The script checks there are 5 different stories and adds the links from the feed data, so the model cannot invent a URL.
4. The digest is saved as Markdown. GitHub Actions runs it daily at 8:00 AM Pakistan time.

## Run locally
```powershell
python -m pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python digest.py
```

## Daily run
Add `GEMINI_API_KEY` as a repository secret (Settings, Secrets and variables, Actions). The workflow is in `.github/workflows/daily-digest.yml`.

Check facts in the source links before posting anything.
