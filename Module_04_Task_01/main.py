from pathlib import Path


def calculate_salary_stats(file_path):
    total = 0.0
    count = 0

    file_path = Path(file_path)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                _, salary_str = line.split(",")
                total += float(salary_str)
                count += 1

        average = round(total / count, 2)
        return round(total, 2), average

    except FileNotFoundError:
        print(f"ERROR: File <<pay_sheet.txt>> not found in the system")
        return 0, 0
    except (ValueError, UnicodeDecodeError):
        print(f"ERROR: Check that the entered data is correct.")
        return 0, 0
    except ZeroDivisionError:
        print(f"ERROR: Data for calculations is missing, please check the file.")
        return 0, 0


if __name__ == "__main__":
    target_file_path = Path(__file__).parent / "pay_sheet.txt"
    total, average = calculate_salary_stats(target_file_path)
    print(f"Total salary amount: {total:.2f}. Average salary: {average:.2f}")
