import os

LINE = "I merely tapped your water glass to check if it was empty; it chose drama, sprinted off the counter, and now you're interrogating the only witness with whiskers."

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
