import pandas as pd
import matplotlib.pyplot as plt

# Read employees CSV file
df = pd.read_csv("employees.csv")

# Bar chart
avg_salary = df.groupby("department")["salary"].mean()

plt.figure()
bars = plt.bar(avg_salary.index, avg_salary.values)
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.bar_label(bars, fmt="%.2f")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# Histogram
plt.figure()
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.show()

# Scatter plot
plt.figure()

for department in df["department"].unique():
    data = df[df["department"] == department]
    plt.scatter(data["id"], data["salary"], label=department)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_plot.png")
plt.show()

# Line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure()
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("line_chart.png")
plt.show()