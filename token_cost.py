
# API cost: $1.25 per million tokens.
# 1.25/1_000_000
PRICE_PER_TOKEN = 0.000_001_25
# Average energy cost per 1000 tokens: 0.3Wh
# Average potato energy: 128Wh
# Average token cost: (128*0.3)/1000
POTATO_PER_TOKEN = 0.000_002_34

def estimate_tokens(text: str) -> int:
    # Estimating tokens at 4/token.
    return max(1, len(text) // 4)

def estimate_cost(prompt:str, response:str = "") -> float:
    prompt_tokens = estimate_tokens(prompt)
    response_tokens = estimate_tokens(response)
    total_tokens = prompt_tokens + response_tokens

    cost = total_tokens * PRICE_PER_TOKEN
    return cost

def estimate_potatoes(prompt:str, response:str = "") -> float:
    prompt_tokens = estimate_tokens(prompt)
    response_tokens = estimate_tokens(response)
    total_tokens = prompt_tokens + response_tokens

    potatoes = total_tokens * POTATO_PER_TOKEN
    return potatoes