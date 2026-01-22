import csv


def load_modules_info(file_path: str) -> dict:
    modules = {}

    with open(file_path, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            if not row:
                continue

            code = row[0].strip()
            parts = code.split("-")  # UFCFHS-30-1
            if len(parts) >= 3:
                modules[code] = (int(parts[1]), int(parts[2]))  # (Credits, Year)

    return modules


def load_student_marks(file_path: str) -> list:
    students = []

    with open(file_path, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            if not row:
                continue
            sid, marks = row[0].strip(), {}
            for i in range(1, len(row), 2):
                if i + 1 < len(row):
                    marks[row[i].strip()] = float(row[i + 1].strip())

            students.append({"id": sid, "marks": marks})

    return students


def save_degree_results(output_path: str, results: list):
    fieldnames = [
        "Student ID",
        "Level 5 Average",
        "Level 6 Average",
        "Final Aggregate",
        "Classification",
        "Level 5 Modules",
    ]

    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
