# 🔐 Password Strength Checker

A Python-based Password Strength Checker that evaluates password security and provides instant feedback through a graphical user interface (GUI).

## 📌 Project Overview

The Password Strength Checker is a mini-project developed using Python to help users understand the strength of their passwords. It evaluates password characteristics and identifies selected weak or predictable password patterns.

## ✨ Features

- **Password Strength Evaluation:** Classifies passwords as Weak, Medium, or Strong.
- **Strength Meter:** Displays password strength visually.
- **Predictable Password Detection:** Identifies selected common and predictable password patterns.
- **Character Validation:** Checks uppercase letters, lowercase letters, numbers, and special characters.
- **Show/Hide Password:** Allows users to view or hide their entered password.
- **Clear Button:** Clears the password input.
- **Security Suggestions:** Provides feedback to improve password strength.
- **Automated Testing:** Uses Python's unittest framework to test password validation logic.

## 🛠️ Technologies Used

- Python
- Tkinter (GUI)
- Regular Expressions
- Unittest (Automated Testing)

## 📂 Project Structure

```text
Password-Strength-Checker/
│
├── main.py
├── password_checker.py
├── test_password_checker.py
├── screenshots/
│   └── password_checker.png
├── README.md
└── .gitignore
```

## ⚙️ Installation and Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/thanujasri-02/password-strength-checker
```

**Step 2: Navigate to the project folder**

```bash
cd password-strength-checker
```

**Step 3: Run the application**

```bash
python main.py
```

## 🧪 Running Automated Tests

Execute the following command:

```bash
python -m unittest -v
```

The automated tests verify the password-checking functionality.

## 📸 Application Screenshot

![Password Strength Checker](screenshots/password_checker.png)

## 🎯 Learning Outcomes

- Improved Python programming skills.
- Learned GUI development using Tkinter.
- Understood password validation and security concepts.
- Implemented automated testing using unittest.
- Gained practical experience in Git and GitHub.

## 🔮 Future Enhancements

- Integration with a compromised-password checking service.
- More advanced password security analysis.
- Password generation functionality.
- Additional security recommendations.

## ⚠️ Disclaimer

This project is an educational password-strength estimator. It does not verify passwords against a breached-password database and does not guarantee that a password is secure.

## 👩‍💻 Author

Hebbani Vedartham Thanujasri

GitHub: https://github.com/thanujasri-02

## Project Status

Completed and tested successfully. The application includes a graphical interface, password strength evaluation, predictable password detection, and automated testing.
