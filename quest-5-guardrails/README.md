# Agent with guardrails

A small agent that searches the web and publishes a post. Publishing is simulated (saved to `published/`).

| Guardrail | How it works | Demo output |
|---|---|---|
| Step limit | At most 6 model calls | `[STOPPED] step limit` |
| Allowed tools | Only `web_search` and `publish_post` run | `[BLOCKED]` |
| Cost cap | Estimates the next call's worst case and stops before passing $0.02 per run | `[STOPPED] cost cap` |
| Human approval | Publishing needs a typed `yes`; anything else rejects | `[APPROVAL]`, `[REJECTED]` |

## Demo (no API key)
```powershell
python -m pip install -r requirements.txt
python demo.py
```

## Real run
```powershell
$env:GEMINI_API_KEY="your-key"
python agent.py
```

The cost figure is an estimate from paid-tier prices; failed calls are not counted.
