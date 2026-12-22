# 🌡️ Konverter Suhu (CLI)

Konverter Suhu is a simple Command Line Interface (CLI) application built with pure Python without external dependencies. The program allows users to convert temperature values between three major temperature scales: **Celsius (°C), Fahrenheit (°F), and Kelvin (K)** while maintaining scientific accuracy through absolute zero validation and providing conversion history during the active session.

---

## ✨ Features

- Multi-unit temperature conversion
- Supports Celsius, Fahrenheit, and Kelvin
- Two-way conversion between all supported units
- Absolute zero physics validation
- Input error handling
- Invalid unit protection
- Session conversion history
- Clean CLI interaction
- No external dependencies required

---

## 🌡️ Supported Conversions

The application supports:

- Celsius (°C) → Fahrenheit (°F)
- Celsius (°C) → Kelvin (K)
- Fahrenheit (°F) → Celsius (°C)
- Fahrenheit (°F) → Kelvin (K)
- Kelvin (K) → Celsius (°C)
- Kelvin (K) → Fahrenheit (°F)

---

## 🧠 Code Architecture

### Hub-and-Spoke Conversion Pattern

All temperature conversions use **Celsius as the intermediate value**.

Flow:

```
Input Temperature
        ↓
Convert to Celsius
        ↓
Convert Celsius to Target Unit
        ↓
Output Result
```

This approach reduces duplicated formulas, improves maintainability, and keeps the conversion logic easy to understand.

---

## 🏗️ Code Structure

### `konversi_suhu()`

A pure function responsible for:

- Temperature calculation
- Unit conversion
- Validation logic
- Returning conversion results

### `main()`

Handles:

- User input
- CLI interaction
- Error messages
- Conversion history display

The separation between logic and interface makes the application easier to test, maintain, and extend into other interfaces such as web applications or GUI programs.

---

## 🛡️ Validation & Error Handling

The application includes:

- Absolute zero validation:
  - `-273.15 °C`
  - `-459.67 °F`
  - `0 K`

- Invalid number handling
- Invalid unit handling
- Exception management using:

```python
try:
except
raise ValueError
```

---

## ⚙️ Requirements

| Requirement | Description |
|-------------|-------------|
| Language | Python 3.x |
| External Library | None |
| Dependency | Standard Library Only |

---

## 🚀 How to Run

Clone or download the project, then run:

```bash
python konverter_suhu.py
```

---

## 💻 Example Usage

```text
=== KONVERTER SUHU SEDERHANA ===
Satuan: C (Celsius), F (Fahrenheit), K (Kelvin)

Masukkan nilai suhu (atau ketik 'q' untuk keluar): 100

Dari satuan (C/F/K): C
Ke satuan (C/F/K): F

Hasil:
100.00 C = 212.00 F


Masukkan nilai suhu (atau ketik 'q' untuk keluar): q


--- Riwayat Konversi ---
1. 100.00 C = 212.00 F

Selesai.
```

---

## 📚 Python Concepts Applied

This project demonstrates fundamental Python programming concepts:

- Functions with type hints

```python
def konversi_suhu(
    nilai: float,
    dari: str,
    ke: str
) -> float:
```

- Control flow:
  - `while`
  - `if / elif / else`
  - `continue`
  - `break`

- Exception handling:
  - `try`
  - `except`
  - `raise ValueError`

- Data structures:
  - `list`
  - `set`

- String formatting:
  - `f-string`

---

## 🎯 Project Goals

This project was created to practice fundamental Python programming concepts, including function design, validation logic, user input handling, clean code structure, and building a practical CLI-based application.

---

## 🌟 Highlights

Konverter Suhu demonstrates how a simple Python application can be designed with clean architecture, reusable logic, scientific accuracy, and reliable user interaction while remaining lightweight and dependency-free.
