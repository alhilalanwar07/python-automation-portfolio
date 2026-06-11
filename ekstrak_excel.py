import pandas as pd
import os

def analyze_excel_file(file_path):
    try:
        # Verify file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Excel file not found: {file_path}")
            
        # Load the Excel file
        excel_data = pd.ExcelFile(file_path)
        
        # Get sheet names
        sheet_names = excel_data.sheet_names
        print("Available sheets:", sheet_names)
        
        # Analyze each sheet
        for sheet in sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet)
            
            print(f"\nSheet: {sheet}")
            print("Shape:", df.shape)
            print("Columns:", df.columns.tolist())
            
            # Data type analysis
            print("\nColumn Data Types:")
            for col in df.columns:
                print(f"{col}: {df[col].dtype}")
            
            # Basic statistics for numeric columns
            numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
            if len(numeric_cols) > 0:
                print("\nNumeric Column Statistics:")
                print(df[numeric_cols].describe())
            
            print("\nFirst 5 rows:")
            print(df.head())
            print("-" * 80)

            # Export analysis to CSV
            output_path = f"{os.path.splitext(file_path)[0]}_{sheet}_analysis.csv"
            df.head().to_csv(output_path, index=False)
            print(f"Analysis exported to: {output_path}")

    except Exception as e:
        print(f"Error analyzing Excel file: {str(e)}")

if __name__ == "__main__":
    file_path = 'E:/CV GARUDA DIGITAL NUSANTARA/anggaran/Tamplate 2023.xlsx'
    analyze_excel_file(file_path)