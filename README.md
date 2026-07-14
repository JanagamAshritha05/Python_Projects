📊 Student Marks Analysis using NumPy

## Description

This project demonstrates how to analyze student marks using the **NumPy** library in Python. A 2D NumPy array is used to store the marks of multiple students across different subjects. The project performs various statistical calculations and generates meaningful insights from the data.

## ✨Features

- Calculate total marks for each student
- Calculate average marks for each student
- Find the highest mark in each subject
- Find the lowest mark in each subject
- Calculate the class average for each subject
- Identify the best-performing student
- Identify the student who needs improvement
- Determine pass/fail status based on average marks
- Assign grades based on average marks
- Rank students based on total marks
- Calculate the standard deviation to measure consistency

## 🛠 Technologies Used

- Python 3
- NumPy

## 📂 Project Structure

```
Student_Marks_Analysis/
│── student_marks_analysis.py
│── README.md
```

## ▶️ How to Run

1. Install NumPy

pip install numpy

2. Run the program

python student_marks_analysis.py

##  Sample Output

==================================================
             STUDENT MARKS ANALYSIS
==================================================

Total Marks:
Ashritha: 450
Ravi: 403
Priya: 460
Kiran: 350
Sneha: 432

Average Marks:
Ashritha: 90.00
Ravi: 80.60
Priya: 92.00
Kiran: 70.00
Sneha: 86.40

Highest Mark per Subject:
Python: 95
MySQL: 95
JavaScript: 92
HTML: 91
CSS: 94

Lowest Mark per Subject:
Python: 65
MySQL: 70
JavaScript: 72
HTML: 68
CSS: 75

Class Average per Subject:
Python: 83.60
MySQL: 84.00
JavaScript: 83.40
HTML: 82.80
CSS: 85.20

Best Student:
Priya (460)

Needs Improvement:
Kiran (350)

Passed Students:
Ashritha (90.00)
Ravi (80.60)
Priya (92.00)
Kiran (70.00)
Sneha (86.40)

Grades:
Ashritha: A+
Ravi: A
Priya: A+
Kiran: B
Sneha: A

Rankings:
Rank 1: Priya (460)
Rank 2: Ashritha (450)
Rank 3: Sneha (432)
Rank 4: Ravi (403)
Rank 5: Kiran (350)

Consistency (Lower = More Consistent):
Ashritha: 3.41
Ravi: 4.45
Priya: 2.45
Kiran: 3.41
Sneha: 2.73
```

## 📚 NumPy Functions Used

- `np.array()`
- `np.sum()`
- `np.mean()`
- `np.max()`
- `np.min()`
- `np.argmax()`
- `np.argmin()`
- `np.argsort()`
- `np.std()`

## 🎯 Learning Outcomes

By completing this project, we will learn how to:

- Create and manipulate NumPy arrays
- Perform statistical operations on arrays
- Use the `axis` parameter for row-wise and column-wise calculations
- Rank and compare data using NumPy functions
- Build a simple real-world data analysis project using Python and NumPy

---



