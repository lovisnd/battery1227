import os

# Candidates weighed: charger-in-another-room, early retirement, 47 tabs,
# front camera, group-chat screenshots, doomscroll, resignation letter.
# Winner: a concrete phone UI moment plus an emergency-reserve reversal.
ENTRY = "Sorry, 12% is my emergency reserve, and 'your ex is typing…' did not qualify."
assert 1 <= len(ENTRY) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
