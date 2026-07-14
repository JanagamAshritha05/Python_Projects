import numpy as np

# Student marks data
students = ["Ashritha", "Ravi", "Priya", "Kiran", "Sneha"]
subjects = ["Python", "MySQL", "JavaScript", "HTML", "CSS"]

# Marks matrix (5 students x 5 subjects)
marks = np.array([
    [95, 88, 92, 85, 90],   # Ashritha
    [78, 82, 75, 88, 80],   # Ravi
    [92, 95, 88, 91, 94],   # Priya
    [65, 70, 72, 68, 75],   # Kiran
    [88, 85, 90, 82, 87]    # Sneha
])

print("=" * 50)
print("      STUDENT MARKS ANALYSIS")
print("=" * 50)

# Total marks per student
total = np.sum(marks, axis=1)
print("\nTotal Marks:")
for i, s in enumerate(students):
    print(f"  {s}: {total[i]}")

# Average marks per student
avg = np.mean(marks, axis=1)
print("\nAverage Marks:")
for i, s in enumerate(students):
    print(f"  {s}: {avg[i]:.2f}")

# Highest mark per subject
max_per_subject = np.max(marks, axis=0)
print("\nHighest Mark per Subject:")
for i, sub in enumerate(subjects):
    print(f"  {sub}: {max_per_subject[i]}")

# Lowest mark per subject
min_per_subject = np.min(marks, axis=0)
print("\nLowest Mark per Subject:")
for i, sub in enumerate(subjects):
    print(f"  {sub}: {min_per_subject[i]}")

# Class average per subject
class_avg = np.mean(marks, axis=0)
print("\nClass Average per Subject:")
for i, sub in enumerate(subjects):
    print(f"  {sub}: {class_avg[i]:.2f}")

# Best student
best_idx = np.argmax(total)
print(f"\nBest Student: {students[best_idx]} ({total[best_idx]})")

# Worst student
worst_idx = np.argmin(total)
print(f"Needs Improvement: {students[worst_idx]} ({total[worst_idx]})")

# Students who passed (avg >= 75)
pass_mask = avg >= 75
print("\nPassed Students:")
for i, s in enumerate(students):
    if pass_mask[i]:
        print(f"   {s} ({avg[i]:.2f})")
    else:
        print(f"   {s} ({avg[i]:.2f})")

# Grade calculation
print("\nGrades:")
for i, s in enumerate(students):
    a = avg[i]
    if a >= 90:
        grade = "A+"
    elif a >= 80:
        grade = "A"
    elif a >= 70:
        grade = "B"
    elif a >= 60:
        grade = "C"
    else:
        grade = "F"
    print(f"  {s}: {grade}")

# Rank students
ranks = np.argsort(total)[::-1]
print("\nRankings:")
for rank, idx in enumerate(ranks):
    print(f"  Rank {rank+1}: {students[idx]} ({total[idx]})")

# Standard deviation (consistency)
std = np.std(marks, axis=1)
print("\nConsistency (Lower = More Consistent):")
for i, s in enumerate(students):
    print(f"  {s}: {std[i]:.2f}")

    

