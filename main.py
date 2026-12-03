from os import getenv, makedirs
from os.path import join as joinpath

JOKE = "I told my boss I work best under pressure, so he replaced my chair with a countdown timer."
TARGET = getenv("MAKEFUN_OUTPUT_DIR", "/output")

makedirs(TARGET, exist_ok=True)
handle = open(joinpath(TARGET, "entry.txt"), "w", encoding="utf-8")
handle.write(JOKE + "\n")
handle.close()
print(JOKE)
