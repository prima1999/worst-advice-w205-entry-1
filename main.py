import os  # standard library only, no dependencies

ENTRY = "My brother said 'just wing the toast,' so at his wedding I thanked his ex by name into a live mic — 200 forks froze and the band stopped."
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(ENTRY)
        output_file.write("\n")


if __name__ == "__main__":
    write_entry()
