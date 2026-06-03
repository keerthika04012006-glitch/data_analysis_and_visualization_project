import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv('student_data.csv')

# Display dataset
print("Dataset:")
print(data)

# Basic analysis
print("\nAverage Marks:")
print(data[['Math', 'Science', 'English']].mean())

# Create bar chart
data.plot(x='Name', y=['Math', 'Science', 'English'], kind='bar')

# Chart title
plt.title("Student Marks Analysis")

# X and Y labels
plt.xlabel("Students")
plt.ylabel("Marks")

# Show chart
plt.savefig("graph_output.png")
plt.show()