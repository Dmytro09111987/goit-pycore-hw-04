from pathlib import Path

def get_cats_info(path: str | Path) -> list[dict[str, str]]:
    cats_list = []
    file_path = Path(path)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                cleaned_line = line.rstrip("\r\n")
                if not cleaned_line.strip():
                    continue

                cat_id, name, age = cleaned_line.split(",")

                cats_list.append({
                    "id": cat_id.strip() or "Information is missing",
                    "name": name.strip() or "Information is missing",
                    "age": age.strip() or "Information is missing",
                })

        return cats_list

    except FileNotFoundError:
        print(f"Error: File <<{file_path.name}>> not found.")
        return []
    except (ValueError, UnicodeDecodeError):
        print(f"Error: Incorrect encoding or data format in <<{file_path.name}>>.")
        return []
    except OSError as e:
        print(f"Error: Could not read file <<{file_path.name}>> ({e}).")
        return []


if __name__ == "__main__":
    target_path = Path(__file__).parent / "Base_our_cats.txt"
    cats_info = get_cats_info(target_path)
for cat in cats_info:
    print(f"id: {cat['id']}, name: {cat['name']}, age: {cat['age']}")