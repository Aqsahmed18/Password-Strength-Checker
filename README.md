# Password Strength Checker 🔐

**VirtualWorks Cyber Security Internship – Task 1**

## 📌 Project Overview

The Password Strength Checker is a Python-based cybersecurity project that evaluates password strength based on multiple security criteria.

The program checks password length, character variety, repeated characters, and common-password patterns. It assigns a numerical score and classifies the password as Weak, Medium, or Strong.

It also provides recommendations to help users create stronger passwords.

## 🎯 Project Objectives

- Understand password security fundamentals.
- Identify weak and commonly used passwords.
- Implement password strength evaluation using Python.
- Apply basic password security practices.
- Provide useful feedback for improving password strength.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Python Modules:** `getpass`, `pathlib`, `csv`
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
Password-Strength-Checker/
│
├── common_passwords.txt
├── getpass_notes.md
├── password_checker.py
├── scoring_scheme.md
├── test_passwords.csv
├── test_password_checker.py
└── README.md
```

## ⚙️ Features

1. **Common Password Detection:** Checks whether the entered password appears in the provided common-password list.
2. **Password Length Validation:** Awards points based on password length.
3. **Character Variety:** Checks for lowercase letters, uppercase letters, digits, and special characters.
4. **Repeated Character Detection:** Identifies three or more identical consecutive characters and deducts a point.
5. **Password Scoring:** Calculates a score based on the defined security criteria.
6. **Strength Classification:** Categorizes passwords as Weak, Medium, or Strong.
7. **Security Recommendations:** Provides suggestions to improve password strength.
8. **Hidden Password Input:** Uses Python's `getpass` module to prevent password characters from appearing during input in supported terminals.

## 📊 Password Scoring System

| Security Criteria | Points |
|---|---:|
| Length of 12 or more characters | +2 |
| Length of 8–11 characters | +1 |
| Contains lowercase letters | +1 |
| Contains uppercase letters | +1 |
| Contains numbers | +1 |
| Contains special characters | +1 |
| Three or more consecutive identical characters | -1 |
| Password found in common-password list | Score becomes 0 |

### Password Strength Classification

| Score | Strength |
|---|---|
| 0–3 | Weak |
| 4–5 | Medium |
| 6 or above | Strong |

**Note:** Passwords found in the common-password list are automatically classified as Weak.

## 🚀 Installation and Execution

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone https://github.com/Aqsahmed18/Password-Strength-Checker.git
```

### Step 3: Navigate to the Project Directory

```bash
cd Password-Strength-Checker
```

### Step 4: Run the Program

```bash
python password_checker.py
```

### Step 5: Enter a Test Password

The program requests a password using hidden input and displays its strength score and recommendations.

**Important:** Use only made-up test passwords. Never enter a real password that you use.

## 🧪 Testing

The program is tested using the 21 sample passwords provided in the VirtualWorks internship materials.

Testing covers:

- Common passwords.
- Empty passwords.
- Short passwords.
- Passwords with repeated characters.
- Passwords with different character combinations.
- Long passphrases.
- Predictable password patterns.

Run the automated tests using:

```bash
python -m unittest -v
```

### Test Results

| Test Category | Expected Result |
|---|---|
| Common password detection | Weak |
| Empty password | Weak |
| Repeated characters | Point deduction |
| Medium-strength password | Medium |
| Strong password | Strong |

All 21 supplied test cases should match the expected labels and scores in `test_passwords.csv`.

## 🔍 Discussion of Special Test Cases

### 1. Long Passphrase: `mangotreebluewindowsky`

This password contains many characters, but it consists entirely of lowercase letters.

Under the example scoring scheme, it receives points for length and lowercase characters but does not receive points for uppercase letters, numbers, or special characters.

This demonstrates a limitation of simple password-strength scoring systems: a long passphrase can receive a lower score even though length contributes significantly to password security.

### 2. Predictable Password: `Abcdefghijk1!`

This password contains uppercase letters, lowercase letters, numbers, and a special character. It also meets the minimum length requirement for the highest length score.

Consequently, it receives the Strong classification under the example scoring scheme.

However, the alphabet sequence makes it predictable. This demonstrates that character variety alone cannot guarantee password security.

A more advanced password checker should identify predictable sequences, keyboard patterns, common substitutions, and estimate password-guessing difficulty.

## Screenshots

### Program Execution
![Program Execution](screenshots/program-execution.png)

### Test Results
![Test Results](screenshots/test-results.png)

## 🔒 Security Considerations

- The program uses `getpass` to hide password input in supported terminals.
- Passwords are not intentionally printed or written to files.
- The common-password list is used to identify easily guessable passwords.
- Real passwords should never be used for testing.
- The program is an educational tool and does not guarantee that a password is completely secure.
- The supplied common-password list is limited and cannot identify every weak password.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and conditional statements.
- String manipulation and character validation.
- File handling.
- Password security concepts.
- Basic cybersecurity awareness.
- Testing and debugging Python applications.
- Writing technical documentation.

---

*Developed as part of Task 1 of the VirtualWorks Cyber Security Internship.*
