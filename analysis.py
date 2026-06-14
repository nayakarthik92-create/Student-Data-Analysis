import pandas as pd

# Sample student data
data = {
    'Name': ['A', 'B', 'C', 'D'],
    'Marks': [85, 78, 92, 70]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nAverage Marks:", df['Marks'].mean())
print("Highest Marks:", df['Marks'].max())
print("Lowest Marks:", df['Marks'].min())
