# ⚖️ BMI Calculator

A desktop BMI (Body Mass Index) calculator developed in Python using Tkinter. The application provides real-time input validation, dynamic visual feedback, and supports both English and Brazilian Portuguese versions.

The project was created to practice GUI development, input validation, conditional logic, and modular programming in Python.

---

## 📌 Features

* BMI calculation using the standard formula:

  ```
  BMI = weight / (height²)
  ```
* Real-time input validation
* Automatic handling of decimal separators
* Error handling for invalid inputs
* Dynamic color-coded BMI classification
* Interactive BMI reference table
* Keyboard shortcut support (Enter key)
* English 🇺🇸 and Brazilian Portuguese 🇧🇷 versions
* Modular project structure

---

## 📂 Project Structure

```text
bmi-calculator/
│
├── English/
│   ├── main.py
│   └── vcmd.py
│
├── Portuguese/
│   ├── main.py
│   └── vcmd.py
│
└── README.md
```

---

## ⚙️ How It Works

The application:

1. Receives the user's weight and height.
2. Validates the input in real time.
3. Calculates the BMI value.
4. Classifies the result according to WHO BMI categories.
5. Displays the result with a corresponding visual indicator.

### BMI Classification Table

| BMI         | Classification    |
| ----------- | ----------------- |
| Below 18.5  | Underweight       |
| 18.5 – 24.9 | Healthy Weight    |
| 25.0 – 29.9 | Overweight        |
| 30.0 – 34.9 | Class I Obesity   |
| 35.0 – 39.9 | Class II Obesity  |
| 40.0+       | Class III Obesity |

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/mxavier-dev/bmi-calculator.git
```

```bash
cd bmi-calculator
```

---

### English Version

```bash
cd English
python main.py
```

---

### Brazilian Portuguese Version

```bash
cd Portuguese
python main.py
```

---

## 🛠 Technologies

* Python 3
* Tkinter
* Event-driven programming
* Input validation
* Modular programming

---

## ✨ Implemented Features

* GUI application development
* Input validation callbacks
* Exception handling
* Dynamic UI updates
* Keyboard event binding
* Conditional rendering
* User feedback system

---

## 📸 Preview

<p align="left">
  <img width="300" height="427" alt="shot-2026-06-26_23-04-56" src="https://github.com/user-attachments/assets/a238f376-ca0c-490e-ab05-3b72472c8023" />
</p>

---

## 💡 Motivation

This project was developed as part of my Python learning journey to practice desktop application development, graphical interfaces, input validation, and software organization principles.

---

## 📫 Contact

Developed by **Matheus de Freitas Xavier** • [Linkedin Profile](https://www.linkedin.com/in/matheus-xavier-a14b0732a)

