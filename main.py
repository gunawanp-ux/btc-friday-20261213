import os

ENTRY = "$94,250 next Friday, 19 Dec 2026 — steady spot ETF inflows meet thin holiday liquidity, so one big buy squeezes shorts higher."

print(ENTRY)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
