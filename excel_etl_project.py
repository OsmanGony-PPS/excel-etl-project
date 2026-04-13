import pandas as pd

try:
    # EXTRACT
    df = pd.read_excel("employees.xlsx")
    print("Original Data")
    print(df)

    # TRANSFORM
    df["salary"] = df["salary"] * 1.20
    df["department"] = df["department"].str.upper()
    # New column (important for clients)
    df["bonus"] = df["salary"] * 0.05

    print("Transformed Data")
    print(df)

    # Load
    df.to_csv("final_employees.csv", index=False)
    print("\n Project Completed")

except Exception as e:
    print("❌ Error:", e)