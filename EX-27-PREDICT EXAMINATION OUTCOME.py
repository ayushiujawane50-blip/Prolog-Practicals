attendance = float(input("Enter Attendance: "))
marks = float(input("Enter Internal Marks: "))

if attendance >= 75 and marks >= 40:
    print("Prediction: Pass")
else:
    print("Prediction: Fail")
