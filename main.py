from pathlib import Path

folder = Path("files")

folder.mkdir(exist_ok=True)

for i, file in enumerate(folder.iterdir(), start=1):
    if file.is_file():
        new_name = folder / f"file_{i}{file.suffix}"
        file.rename(new_name)

print("Archivos renombrados.")
