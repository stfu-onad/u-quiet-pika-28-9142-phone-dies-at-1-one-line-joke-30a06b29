import os

# One line, one breath: battery triage, betrayed by the pocket flashlight.
JOKE = (
    "At 1%, I start throwing apps overboard like luggage on a sinking ship, "
    "and the flashlight burning in my pocket takes us all down."
)


def main():
    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
