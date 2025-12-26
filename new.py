# Step 1: Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Create a sample dataset
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"],
    "Sales": [120, 250, 90, 150, 80]
}

df = pd.DataFrame(data)  # Convert to a pandas DataFrame

# Step 3: Show the dataset
print("Sales Data:")
print(df)

# Step 4: Basic analysis
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
print("\nTotal Sales:", total_sales)
print("Average Sales:", average_sales)

# Step 5: Create a bar chart
plt.bar(df["Product"], df["Sales"], color='skyblue')
plt.title("Product Sales")
plt.xlabel("Products")
plt.ylabel("Units Sold")
plt.show()
