# Fundamentals of Computer Programming (FC)

[![C/C++](https://img.shields.io/badge/C%2FC%2B%2B-Catch2-blue.svg)]() [![Python](https://img.shields.io/badge/Python-Flask%20%7C%20pytest-green.svg)]()

Course assignments, exams, and lab work for **Fundamentals of Computer Programming** (Fall 2019, Iran University of Science and Technology, Instructor: Dr. Sauleh Eetemadi).

Course page: https://www.sauleh.ir/fc98/

## Repository Structure

| Folder | Topic | Language / Stack |
| --- | --- | --- |
| `Hackathon/` | Library Management System web application (add, search, delete books) | Python, Flask, SQLite, HTML/CSS |
| `CA1/` | C Assignment 1: Memory, pointers, strings, and bitwise operations | C / C++ (Catch2) |
| `Math1/` | Math Assignment 1: Function plotting, polygon drawing, and Taylor series for `cos(x)` | Python, NumPy, Matplotlib |
| `CA2/` | C Assignment 2: 1D/2D/jagged arrays, structs and memory layout, dynamic memory, function pointers | C / C++ (Catch2) |
| `Exam1/` | Programming Exam 1: Distance, polynomials, digit sum, list filtering | Python (pytest) |
| `FinalExam/` | Programming Exam 2: Strings, patterns, function pointers, structs, memory inspection, Taylor `cos` and binary-search `arccos` | C / C++ (Catch2) and Python (pytest) |
| `LabExam/` | Computer Lab Exam: Git/CMD file management, archive diff report, Word XML inspection, Excel formulas, LaTeX title page | CMD, Word/XML, Excel, LaTeX |

## Running the Tests

### C / C++ Tests (Catch2)

```bash
# CA1
g++ -std=c++11 CA1/memory_test.cpp -o memory_test && ./memory_test
g++ -std=c++11 CA1/string_test.cpp -o string_test && ./string_test
g++ -std=c++11 CA1/bits_test.cpp -o bits_test && ./bits_test

# CA2
g++ -std=c++11 CA2/myarray_test.cpp -o myarray_test && ./myarray_test
g++ -std=c++11 CA2/struct_test.cpp -o struct_test && ./struct_test
g++ -std=c++11 CA2/dynamic_memory_test.cpp -o dynamic_memory_test && ./dynamic_memory_test
g++ -std=c++11 CA2/function_pointer_test.cpp -o function_pointer_test && ./function_pointer_test

# FinalExam
g++ -std=c++11 FinalExam/main_test.cpp FinalExam/exam.cpp -o final_exam_test && ./final_exam_test
```

### Python Tests (pytest)

```bash
pytest -v Math1/Q2/Q2_test.py Exam1/exam1_test.py FinalExam/exam_test.py Hackathon/test_app.py
```

### Hackathon Web App

```bash
cd Hackathon
pip install -r requirements.txt
python app.py
```

## License & Contact

- **License:** See repository `LICENSE` file (if present); otherwise all rights reserved for educational/portfolio viewing.
- **Author:** [Alireza Sepehri](https://github.com/AlirezasDev) · [LinkedIn](https://www.linkedin.com/in/alsep/) · [alsep.ir](https://alsep.ir)
