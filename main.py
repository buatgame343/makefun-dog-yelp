"""One-line dog Yelp review entry."""

import os

LINE = "Living with my human: five stars for snacks and belly rubs, minus one because the vacuum monster visits weekly and the couch spot is never truly mine."

print(LINE)
if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
