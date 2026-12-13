
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def read_file(filepath: str) -> str:
    """Read a text file from the project's data directory."""

    try:
        DATA_DIR.mkdir(exist_ok=True)

        base_dir = DATA_DIR.resolve()
        target = (base_dir / filepath).resolve()

        if not target.is_relative_to(base_dir):
            return "Error: Access outside the data directory is prohibited."

        if not target.exists():
            return f"Error: File '{filepath}' does not exist."

        if not target.is_file():
            return "Error: The specified path is not a file."

        if target.suffix.lower() not in (".txt", ".md", ".csv", ".json"):
            return "Error: Unsupported file format."

        if target.stat().st_size > 1_000_000:
            return "Error: File exceeds the 1 MB limit."

        content = target.read_text(encoding="utf-8")

        return f"File contents:\n{content}"

    except UnicodeDecodeError:
        return "Error: File is not valid UTF-8 text."

    except OSError as e:
        return f"File reading error: {str(e)}"


if __name__ == "__main__":
    print(read_file("sample.txt"))
