# Brute Force Password Generator (Modular)

This project is a Python-based tool designed to generate valid passwords based on a specific set of "hacker" constraints. It uses a **recursive backtracking algorithm** to efficiently generate combinations and filters them against a strict rule set.

The project is structured modularly to separate configuration, validation logic, and execution flow.

## Project Structure

The code is divided into four distinct files to ensure maintainability and clean separation of concerns:

- `main.py`: **Entry point**. Handles user input and initiates the program.
- `generator.py`: **Logic**. Contains the recursive algorithm to build passwords.
- `validator.py`: **Rules**. Checks if a password meets the specific criteria.
- `config.py`: **Data**. Stores character sets and file path settings.
- `README.md`: **Documentation**.

## How It Works

1. **`main.py`** captures the desired password length from the user.
2. It calls **`generator.py`**, which starts building passwords character by character using recursion.
3. **`generator.py`** uses "pruning" (optimization) to immediately discard passwords that start with invalid characters (digits or symbols).
4. Once a password reaches the target length, it is passed to **`validator.py`**.
5. **`validator.py`** checks the password against the 4 specific rules (see below).
6. Valid passwords are saved to `valid_passwords.txt` and printed to the console.

## The Rules

The program enforces the following constraints on every password:

1. **Composition:** Must contain characters from:
    - Uppercase: `{A, B, C, D, E}`
    - Lowercase: `{a, b, c, d, e}`
    - Digits: `{1, 2, 3, 4, 5}`
    - Symbols: `{$, &, %}`
2. **Start:** Must start with a letter (Uppercase or Lowercase).
3. **Max Caps:** No more than 2 Uppercase letters.
4. **Max Symbols:** No more than 2 Special Symbols.
5. **Variety:** Must include at least one element from **each** of the four categories.

## Time Complexity Analysis

This algorithm is based on **Brute Force with Pruning**.

### Variables

- **$L$**: The user-defined length of the password.
- **$N$**: The total size of the character pool (18 characters: 5 upper + 5 lower + 5 digits + 3 symbols).

## 🚀 Usage

### Prerequisites

- Python 3.x installed on your system.

### Running the Program

1. Open your terminal or command prompt.
2. Navigate to the directory containing the files.
3. Run the main script:

   ```bash
   python main.py
   ```
