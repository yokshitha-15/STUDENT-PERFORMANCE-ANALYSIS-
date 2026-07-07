import pandas as pd
import matplotlib.pyplot as plt

# Read CSV File
df = pd.read_csv("student_data.csv")

# Calculate Average
df["Average"] = (df["Math"] + df["Science"] + df["English"]) / 3

# Grade Calculation
def grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "F"

df["Grade"] = df["Average"].apply(grade)

# Pass / Fail
df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 35 else "Fail")

# Display Data
print("\n===== STUDENT PERFORMANCE REPORT =====")
print(df)

# Top Performer
top = df.loc[df["Average"].idxmax()]
print("\nTop Performer")
print(top)

# Class Average
print("\nClass Average:", round(df["Average"].mean(),2))

print("\n====TOP 3 STUDENTS ====")
top3 = df.sort_values(by="Average", ascending=False).head(3)
print(top3[["Name","Average","Grade"]])

print("\n=== SUBJECT WISE AVERAGE ====")
print("Math Average: ",
round(df["Math"].mean(),2))
print("Science Average: ",
round(df["Science"].mean(),2))
print("English Average: ",
round(df["English"].mean(),2))

print("\n===== HIGHEST MARKS =====")
print("Math    :", df["Math"].max())
print("Science :", df["Science"].max())
print("English :", df["English"].max())

print("\n===== LOWEST MARKS =====")
print("Math    :", df["Math"].min())
print("Science :", df["Science"].min())
print("English :", df["English"].min())


plt.figure(figsize = (8,5))
plt.bar(df["Name"],df["Average"])
plt.title("Student Average marks")
plt.xlabel("Student Name")
plt.ylabel("Average")
plt.show()

plt.figure(figsize = (8,5))
plt.plot(df["Name"],df["Attendance"], marker ="o")
plt.title("Student Attendance marks")
plt.xlabel("Student Name")
plt.ylabel("Attendance")
plt.grid(True)
plt.show()