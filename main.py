import os

TEXT = (
    "Second Sock Day: wear two mismatched socks, swap them at 7:07 "
    "so your left foot leads, and march one proud lap past the kettle."
)


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o777)
    except OSError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
