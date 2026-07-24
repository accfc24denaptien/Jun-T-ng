import requests

joke = requests.get(
    "https://official-joke-api.appspot.com/random_joke"
).json()

text = f"""# Joke

{joke['setup']}

{joke['punchline']}
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(text)

print("README updated")
