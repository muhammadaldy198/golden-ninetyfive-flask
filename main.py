# SPDX-License-Identifier: MIT
import os

# Golden Ninety-Five Decigram: 95g, 17.1g fragrance + 77.9g alcohol.
# Vanilla heaviest 2.9g, bergamot smallest 0.2g. Checkpoints 7.0/15.1/17.1.
RECIPE = (
    "Golden Ninety-Five Decigram, a J'adore-inspired perfume for "
    "one 95g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 77.9g perfumer's "
    "alcohol, base first: vanilla 2.9g, musk 1.9g, cedar 1.3g, "
    "blackberry 0.9g; scale checkpoint 7.0g, reweigh if it "
    "misses. Heart next: jasmine 2.1g, rose 1.7g, "
    "lily-of-the-valley 1.1g, tuberose 0.8g, freesia 0.7g, plum "
    "0.7g, orchid 0.6g, violet 0.4g; checkpoint 15.1g. Top last: "
    "pear 0.5g, magnolia 0.4g, melon 0.3g, peach 0.3g, mandarin "
    "0.3g, bergamot 0.2g, smallest because it shouts; checkpoint "
    "17.1g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
