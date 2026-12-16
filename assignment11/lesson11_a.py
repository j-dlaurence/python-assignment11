# Lesson 11.1 - Plotting with Pandas
# df.plot() builds a Matplotlib chart straight from the DataFrame; plt.show() displays it
import pandas as pd
import matplotlib.pyplot as plt

# Load a dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [100, 150, 200, 250, 300, 350],
    "Expenses": [80, 120, 180, 200, 220, 300]
}
df = pd.DataFrame(data)

# Line Plot
df.plot(x="Month", y=["Sales", "Expenses"], kind="line", title="Sales vs. Expenses")
#plt.show()

# Bar Plot
df.plot(x="Month", y="Sales", kind="bar", color="skyblue", title="Monthly Sales")
#plt.show()

# Histogram - extra: the third plot type from the lesson
df["Expenses"].plot(kind="hist", bins=5, title="Distribution of Expenses")
plt.show()
