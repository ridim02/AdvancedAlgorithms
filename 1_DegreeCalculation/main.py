from file_handler import load_modules_info, load_student_marks, save_degree_results
from processor import process_student_performance
import os


def main():
    os.chdir("../dataset/task1_1")
    datasetDir = os.getcwd()

    modulesFileName = "cs_modules.csv"
    modulesDir = os.path.join(datasetDir, modulesFileName)

    marksFileName = "task1_1_marks.csv"
    marksDir = os.path.join(datasetDir, marksFileName)

    modules = load_modules_info(modulesDir)
    students = load_student_marks(marksDir)

    results = []
    for s in students:
        outcome = process_student_performance(s, modules)
        results.append(outcome)

    # Alternatively, can use List Comprehension as: results = [process_student_performance(s, modules) for s in students]
    # List comprehension is faster but more difficult to read

    save_degree_results("degree_results.csv", results)

    print(f"Success: Processed {len(results)} students.")


if __name__ == "__main__":
    main()
