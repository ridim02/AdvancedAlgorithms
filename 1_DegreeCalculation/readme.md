# UWE Degree Classification System (v2.0)

This project is a modularized Python automation tool designed to calculate degree classifications according to the **UWE 23/24 Academic Regulations**. It processes student marks from CSV files, identifies passing status, optimizes Level 5 module selection, and applies the final university weighting ratios.

## Project Structure

The project is organized into four distinct modules to ensure high maintainability and clean code separation:

1. **`main.py`**: The orchestration layer. It handles the high-level workflow, calling the data loader, the processor, and the results saver.
2. **`knapsack.py`**: The algorithmic engine. It uses Dynamic Programming to solve the "Best 100 Credits" optimization problem for Level 5.
3. **`file_handler.py`**: The Data I/O layer. It parses the specific pair-based CSV marks format and handles file exports.
4. **`processor.py`**: The logic layer. This is where the academic regulations are interpreted and applied to each student.

## Academic Regulations Implemented

The system automates the following specific rules:

### 1. The Global Pass Requirement

A student must achieve a mark of **40% or higher** in every single module across all years. If any single module is failed, the student is ineligible for an honors classification and is marked as "FAIL."

### 2. Level 5: Best 100 Credits (Optimization)

For Year 2, the university only counts the best 100 credits.

- The system treats this as a **0/1 Knapsack Problem**.
- It selects modules that maximize the weighted score while staying under or at the 100-credit limit.
- **Pass/Fail modules** (0 credits) are automatically excluded from the average calculation.

### 3. Level 6: All Credits

For Year 3, the rule is simpler: every credit-bearing module attempted is included in a weighted average calculation.

### 4. Final Aggregation (3:1 Ratio)

The degree honors are determined by a weighted ratio of the two years:

- **Level 6** accounts for **75%** (weight of 3).
- **Level 5** accounts for **25%** (weight of 1).

## Technical Logic Breakdown

### `processor.py` (Line-by-Line)

- **Validation**: Iterates through all marks; if any `mark < 40`, returns a FAIL dictionary immediately.
- **Filtering**: Separates modules by the "Year" digit in the module code (e.g., `-2` for Level 5).
- **L5 Calculation**: Passes Level 5 candidates to the Knapsack function. Divides the resulting weighted sum by the actual credits used.
- **L6 Calculation**: Calculates a standard weighted mean (Sum of Mark × Credits / Total Credits) for all Year 3 modules.
- **Ratio Application**: Calculates `(L6_Avg * 3 + L5_Avg) / 4`.
- **Classification**: Uses a helper function to map the final percentage to a band (First Class, 2.1, 2.2, etc.).

### `knapsack.py` (Algorithm Details)

The optimization uses a **Dynamic Programming** matrix (`dp[items][credits]`):

1. **Filling the Table**: For each module, we decide whether to "Keep" or "Skip" by comparing the potential score of adding the module versus the best previous score for that capacity.
2. **Floating Point Precision**: Uses an **Epsilon (`1e-9`)** value during backtracking. This ensures that tiny binary rounding errors (e.g., `70.0` being stored as `69.999999`) do not cause the algorithm to skip valid modules.
3. **Backtracking**: Works backward from the bottom-right of the matrix to identify exactly which module codes were selected for the optimal score.

## How to Use

### 1. Prerequisites

- Python 3.x
- `cs_modules.csv` (Contains module codes and names)
- `task1_1_marks.csv` (Contains student IDs and module/mark pairs)

### 2. Execution

Run the system from your terminal:

```bash
python main.py
```
