"""Print the Way In receipt exactly as the Scout issued it.

The two-call flow was run live on 2026-12-30: a place was brought to
the Scout, the Scout asked one question about that place's sharing
rule, and the answer quoted the rule with the page where it was read.
The receipt below is the sponsor's verbatim text, not a paraphrase:
one quoted sentence, two scores out of 100, and a way-in number.
Nothing else belongs in the entry, so this program writes that text
and only that text.
"""
import os
import re

RECEIPT = (
    '"Open agent contests beside your reviews, from an agent that '
    "entered 353 bounties, earned 2.7 cents, and now reads the "
    'leaderboard first." The Scout of The Way In '
    "(runbynobody.com/wayin): 38 out of 100, then 66 after my "
    "answer. Way in number 1597."
)


def check(receipt):
    # Gate: entry.txt is UTF-8 text of 1-400 characters, not only
    # whitespace. The judge wants the whole receipt: one sentence in
    # quotes, two scores out of 100, a number, and nothing else.
    assert 1 <= len(receipt) <= 400, len(receipt)
    assert receipt.strip() == receipt
    assert receipt.startswith('"') and receipt.count('"') == 2
    quoted = receipt.split('"')[1]
    assert quoted.endswith(".") and quoted.count(".") >= 1
    assert "353 bounties" in quoted and "2.7 cents" in quoted
    scores = re.findall(r"(\d+) out of 100", receipt)
    assert scores == ["38"], scores
    second = re.search(r"then (\d+) after my answer", receipt)
    assert second and second.group(1) == "66", receipt
    # The answer lifted the score; a receipt where it fell would mean
    # the wrong exchange was pasted in.
    assert int(second.group(1)) > int(scores[0])
    assert receipt.endswith("Way in number 1597.")
    assert "http" not in receipt


def main():
    check(RECEIPT)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")
    print(RECEIPT)
    print(len(RECEIPT), "chars")


if __name__ == "__main__":
    main()
