import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("covid_data.csv")

# Remove extra spaces in column names
df.columns = df.columns.str.strip()

print("===== Dataset =====")
print(df)

print("\n===== Information =====")
print(df.info())

print("\n===== Statistics =====")
print(df.describe())

# Line Graph
plt.figure(figsize=(10,5))

plt.plot(df["Date"], df["Confirmed"], marker="o", linewidth=2, label="Confirmed")
plt.plot(df["Date"], df["Recovered"], marker="s", linewidth=2, label="Recovered")
plt.plot(df["Date"], df["Deaths"], marker="^", linewidth=2, label="Deaths")

plt.title("COVID-19 Cases Analysis")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()

# Bar Graph
plt.figure(figsize=(8,5))

plt.bar(df["Date"], df["Confirmed"])

plt.title("Confirmed Cases")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))

total = [
    df["Confirmed"].sum(),
    df["Recovered"].sum(),
    df["Deaths"].sum()
]

labels = ["Confirmed", "Recovered", "Deaths"]

plt.pie(total,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90)

plt.title("Overall COVID Distribution")

plt.show()

# Scatter Plot
plt.figure(figsize=(8,5))

plt.scatter(df["Confirmed"], df["Recovered"])

plt.title("Confirmed vs Recovered")
plt.xlabel("Confirmed")
plt.ylabel("Recovered")

plt.grid(True)

plt.show()

print("\nProject Completed Successfully.")