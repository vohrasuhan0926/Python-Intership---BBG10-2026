from pathlib import Path

file = Path("notes.txt")

if not file.exists():
    file.touch()

print("File Size:", file.stat().st_size, "bytes")
print("File Extension:", file.suffix)