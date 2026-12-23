"""A minimal tool-using AI: Gemini looks up product prices in a local file."""

import json
import sys
from pathlib import Path

from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"
PRODUCTS_FILE = Path(__file__).with_name("products.json")
MAX_TURNS = 5

# 1. Describe the tool. The model only sees this, never the Python code.
PRICE_TOOL = types.FunctionDeclaration(
    name="get_product_price",
    description="Look up the price (PKR) of one product in the shop's catalogue.",
    parameters_json_schema={
        "type": "object",
        "properties": {
            "product_name": {"type": "string", "description": "e.g. 'wireless mouse'"}
        },
        "required": ["product_name"],
    },
)
CONFIG = types.GenerateContentConfig(
    tools=[types.Tool(function_declarations=[PRICE_TOOL])]
)


def get_product_price(product_name: str) -> dict:
    """The real function. It runs on your machine, not on the model's."""
    products = json.loads(PRODUCTS_FILE.read_text(encoding="utf-8"))
    wanted = product_name.strip().lower()
    for name, price in products.items():
        if name.lower() == wanted:
            return {"product": name, "price_pkr": price}
    return {"error": f"'{product_name}' not found", "available": list(products)}


def run_tool(name: str, tool_input: dict) -> dict:
    if name == "get_product_price":
        return get_product_price(**tool_input)
    return {"error": f"Unknown tool: {name}"}


def ask(client, question: str) -> str:
    contents = [types.Content(role="user", parts=[types.Part(text=question)])]

    for _ in range(MAX_TURNS):
        # 2. Send the conversation and the tool list.
        response = client.models.generate_content(
            model=MODEL, contents=contents, config=CONFIG
        )

        # 3. No tool requested: this is the final answer.
        if not response.function_calls:
            return response.text

        # Keep the model's request in the history, unchanged.
        contents.append(response.candidates[0].content)

        # 4. Run each requested tool.
        results = []
        for call in response.function_calls:
            output = run_tool(call.name, call.args)
            print(f"[tool] {call.name}({call.args}) -> {output}")
            results.append(
                types.Part(
                    function_response=types.FunctionResponse(
                        id=call.id, name=call.name, response=output
                    )
                )
            )

        # 5. Send the results back, then loop.
        contents.append(types.Content(role="user", parts=results))

    return "Stopped: too many tool calls."


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "How much is the wireless mouse?"
    print(ask(genai.Client(), question))
