"""
Data Analysis Intro with Pandas

To run this, you would need to install pandas:
pip install pandas
"""

def data_analysis_example():
    try:
        import pandas as pd
        
        print("--- Data Analysis with Pandas ---")
        
        # Create a simple DataFrame (like an Excel spreadsheet in memory)
        data = {
            'Name': ['Alice', 'Bob', 'Charlie', 'David'],
            'Age': [25, 30, 35, 28],
            'Salary': [50000, 60000, 75000, 55000]
        }
        
        df = pd.DataFrame(data)
        
        print("\nOur Dataset:")
        print(df)
        
        print("\nBasic Statistics:")
        print(f"Average Age: {df['Age'].mean()}")
        print(f"Highest Salary: ${df['Salary'].max()}")
        
        print("\nPeople earning more than 55k:")
        high_earners = df[df['Salary'] > 55000]
        print(high_earners)
        
    except ImportError:
        print("The 'pandas' library is not installed.")
        print("Data Analysis in Python relies heavily on pandas.")
        print("To try this example, run: pip install pandas")

if __name__ == "__main__":
    data_analysis_example()
