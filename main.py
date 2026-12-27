import os

ENTRY = """Pell & Pine sells refillable fountain-pen ink by post, three colours, bottled on Tuesdays.
Job: rewrite three checkout errors, under 18 words each, no apology and no jargon, so a buyer knows what to do next.
Work:
1. Something went wrong with your payment.
2. Your address could not be verified.
3. This item is unavailable.
Lead, 61: "Each says we failed. None says whether money moved, or what to do."
Work again:
1. Your card was declined; no charge was made. Try another card. Your ink stays reserved 15 minutes.
2. We could not match that postcode. Check its last two letters; nothing was charged or posted.
3. Bramble Black sold out at 09:12. Join the list; we write before the next bottling, not after.
Lead, 94: "Now a stranger can act without writing to us. You're hired. The password page is yours."
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
