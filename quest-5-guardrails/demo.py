"""Shows each guardrail with a scripted model. No API key or internet needed."""
from types import SimpleNamespace as NS

from google.genai import types

import agent


class ScriptedModel:
    """Always asks for the same tool, then finishes if told to."""
    def __init__(self, tool, args, turns=99):
        self.models, self.turns = self, turns
        self.call = types.FunctionCall(id="1", name=tool, args=args)

    def generate_content(self, **_):
        self.turns -= 1
        usage = NS(prompt_token_count=1000, candidates_token_count=500, thoughts_token_count=0)
        if self.turns < 0:
            return NS(function_calls=None, text="Finished.", usage_metadata=usage)
        content = types.Content(role="model", parts=[types.Part(function_call=self.call)])
        return NS(function_calls=[self.call], candidates=[NS(content=content)],
                  usage_metadata=usage)


agent.TOOLS["web_search"] = lambda query: {"results": []}  # offline for the demo
search = ("web_search", {"query": "trends"})

print("\n=== 1. Step limit ===")
print(agent.run(ScriptedModel(*search), "demo", max_steps=3))
print("\n=== 2. Allowed-tool list ===")
print(agent.run(ScriptedModel("delete_files", {}, turns=1), "demo"))
print("\n=== 3. Cost cap ===")
print(agent.run(ScriptedModel(*search), "demo", cost_cap=0.005))
print("\n=== 4. Human approval (type no, then run again and type yes) ===")
print(agent.run(ScriptedModel("publish_post", {"text": "Demo post"}, turns=1), "demo"))
