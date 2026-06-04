import random

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break. Now it won't stop sending me vacation ads.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself.",
    "A SQL query goes into a bar, walks up to two tables and asks: 'Can I join you?'"
]

def get_random_jokes(count: int = 3) -> list[str]:
    """Return a list of `count` randomly selected jokes from the hardcoded list."""
    if count > len(JOKES):
        raise ValueError(f"Requested {count} jokes but only {len(JOKES)} available.")
    return random.sample(JOKES, count)
