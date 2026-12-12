import os

NOTICE = (
    "Your session has expired and took your 2,000 unsaved words with it; "
    "please log in again — we kept your username, just not anything you typed."
)


def emit() -> None:
    folder = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(NOTICE)


if __name__ == "__main__":
    emit()
