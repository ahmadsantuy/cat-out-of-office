import os

ENTRY = (
    "Thank you for your email. My human is away for 6 days, so I have "
    "taken his chair, changed the Wi-Fi password twice, and filed your "
    "message under the rug."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert len((ENTRY + "\n").encode("utf-8")) <= 201
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
