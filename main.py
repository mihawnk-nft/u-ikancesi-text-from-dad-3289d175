# Text From Dad — make.fun entry.
# Writes one dad text (1-160 characters) to /output/entry.txt.
# Pure standard library, deterministic: the same bytes on every run,
# no network, no randomness.
import os

LINE = (
    "I can see your location. You're not 'almost home,' you're at "
    "Taco Bell. Two crunchy tacos and I saw nothing."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
