"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""

import os
import time
from typing import Any, Callable
from openai import OpenAI

# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"

# Initialize client (using mock key for tests)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "sk-mock-key"))


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
        prompt: str,
        model: str = OPENAI_MODEL,
        temperature: float = 0.7,
        top_p: float = 0.9,
        max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API and return the response text + latency.
    """
    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens
    )

    latency = time.perf_counter() - start_time
    response_text = response.choices[0].message.content
    return response_text, latency


# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
        prompt: str,
        temperature: float = 0.7,
        top_p: float = 0.9,
        max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API using gpt-4o-mini.
    """
    return call_openai(
        prompt=prompt,
        model=OPENAI_MINI_MODEL,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens
    )


# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    """
    Call both models and return comparison data + cost estimate.
    """
    res4o, lat4o = call_openai(prompt)
    res_mini, lat_mini = call_openai_mini(prompt)

    # Cost estimate logic: 0.75 words ≈ 1 token
    estimated_tokens = len(res4o.split()) / 0.75
    cost_estimate = (estimated_tokens / 1000) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]

    return {
        "gpt4o_response": res4o,
        "mini_response": res_mini,
        "gpt4o_latency": lat4o,
        "mini_latency": lat_mini,
        "gpt4o_cost_estimate": cost_estimate
    }


# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    """
    Run an interactive streaming chatbot in the terminal.
    Maintains the last 3 turns (6 messages).
    """
    history = []
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["quit", "exit"]:
            break

        history.append({"role": "user", "content": user_input})

        # Trim history to the last 3 turns (1 turn = user + assistant = 2 messages)
        # So last 3 turns = last 6 messages
        current_messages = history[-6:]

        print("AI: ", end="", flush=True)
        stream = client.chat.completions.create(
            model=OPENAI_MINI_MODEL,
            messages=current_messages,
            stream=True
        )

        full_response = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            print(delta, end="", flush=True)
            full_response += delta

        history.append({"role": "assistant", "content": full_response})


# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
        fn: Callable,
        max_retries: int = 3,
        base_delay: float = 0.1,
) -> Any:
    """
    Call fn() with exponential backoff on failure.
    """
    last_exception = None
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            last_exception = e
            if attempt < max_retries:
                time.sleep(base_delay * (2 ** attempt))
    raise last_exception


# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Run compare_models on each prompt in the list.
    """
    results = []
    for p in prompts:
        res = compare_models(p)
        res["prompt"] = p
        results.append(res)
    return results


# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Format results as a readable text table.
    """
    header = f"{'Prompt':<20} | {'GPT-4o':<20} | {'Mini':<20} | {'Lat 4o':<7} | {'Lat Mini':<7}"
    separator = "-" * len(header)
    lines = [header, separator]

    for r in results:
        # Truncate to 40 chars as suggested in template hint
        p = (r['prompt'][:17] + '...') if len(r['prompt']) > 20 else r['prompt']
        r4 = (r['gpt4o_response'][:17] + '...') if len(r['gpt4o_response']) > 20 else r['gpt4o_response']
        rm = (r['mini_response'][:17] + '...') if len(r['mini_response']) > 20 else r['mini_response']

        line = f"{p:<20} | {r4:<20} | {rm:<20} | {r['gpt4o_latency']:<7.2f} | {r['mini_latency']:<7.2f}"
        lines.append(line)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()