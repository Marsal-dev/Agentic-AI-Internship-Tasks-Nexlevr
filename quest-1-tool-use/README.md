# My first tool-using AI

An AI model (Google Gemini, free tier) answers price questions by calling one Python function, `get_product_price`, which reads `products.json`.

## Run it

You need Python 3.9+ and a free Gemini API key from https://aistudio.google.com/apikey (no card needed; do not enable billing). Free-tier prompts may be used by Google, so send no private data.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
export GEMINI_API_KEY="your-key"   # PowerShell: $env:GEMINI_API_KEY="your-key"
python agent.py "How much is the webcam?"
```

## The tool-use loop

```
question -> model -> tool request -> your code runs it -> result -> model -> answer
```

1. **Define the tool.** `TOOLS` gives the model a name, a description and a JSON schema for the input. The model never sees the Python code.
2. **Send the question.** The user's message and the tool list go to the API.
3. **Model decides.** If it needs a price, the reply contains a `function_call` with the tool name and arguments. Otherwise the reply is the final answer.
4. **Your code runs the tool.** The model only *asks*. `run_tool` actually reads the file.
5. **Return the result.** The model's reply is added to the history, followed by a `function_response` with the matching id and name. The loop then calls the model again, which now answers in plain language.

## Safety choices

- `MAX_TURNS` stops an endless loop.
- A missing product returns an error plus the available names, so the model can recover instead of inventing a price.
- The API key comes from an environment variable and is never committed.
