from pathlib import Path

ENTRY_LINE = (
    "Thank you kindly for leaving two drops in the 8:11 AM Bunn pot; "
    "I'll be just as generous on your 2:00 PM Deloitte reference call."
)


def write_entry(text: str) -> None:
    payload = text + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    write_entry(ENTRY_LINE)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
