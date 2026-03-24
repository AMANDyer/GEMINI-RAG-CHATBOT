# src/utils.py
def calculate_cost(prompt_tokens: int, output_tokens: int):
    input_cost = (prompt_tokens / 1_000_000) * 0.075
    output_cost = (output_tokens / 1_000_000) * 0.30
    return round(input_cost + output_cost, 6)