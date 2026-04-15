while True:
    try:
        # Enter the marks of subject1
        grade_probability = int(input("Enter marks for Probability:"))
        if grade_probability < 0 or grade_probability > 100:
            print("Marks should be between 0 and 100 only.")
            continue
        break
    except ValueError:
        print("Error: Please enter numbers only, not alphabets.")

while True:
    try:
        # Enter the marks of subject2
        grade_statistics = int(input("Enter marks for Statistics:"))
        if grade_statistics < 0 or grade_statistics > 100:
            print("Marks should be between 0 and 100 only.")
            continue
        break
    except ValueError:
        print("Error: Please enter numbers only, not alphabets.")

# Now both grades are valid
avg = (grade_probability + grade_statistics) / 2

if avg >= 90:
    grade = "A"
elif avg >= 80:
    grade = "B"
elif avg >= 70:
    grade = "C"
elif avg >= 60:
    grade = "D"
else:
    grade = "Fail"

print("Average:", avg)
print("Grade:", grade)