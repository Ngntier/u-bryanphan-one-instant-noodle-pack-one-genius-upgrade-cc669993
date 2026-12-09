import os


ENTRY = (
    "Whisk one raw egg yolk with a ladle of steaming broth into golden, "
    "glossy yolk-silk, then toss the noodles through until every springy "
    "strand shines custard-rich and clinging."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
