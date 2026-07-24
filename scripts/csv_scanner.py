from pathlib import Path
project_folder = Path("data")
print(project_folder)
print(project_folder.exists())
for file in project_folder.iterdir():
    if file.is_file() and file.suffix == ".csv":
        with open(file, "r") as f:
            rows = len(f.readlines())
            print(f"{file.name} |{file.stat().st_size} bytes | {rows} rows")