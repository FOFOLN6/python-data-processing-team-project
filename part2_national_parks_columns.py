import pandas as pd
import os

print("=" * 60)
print("NP_SUMMARY - Part 2 Data Processing")
print("=" * 60)

file_name = 'np_summary.sas7bdat'

if not os.path.exists(file_name):
    print(f"ERROR: File '{file_name}' not found!")
    print("\nCurrent folder contains:")
    for f in os.listdir('.'):
        print(f"  - {f}")
    exit()

print(f"\nLoading file: {file_name}")
df = pd.read_sas(file_name, format='sas7bdat', encoding='latin1')  # decode text so values read 'NP', not b'NP'
print(f"File loaded successfully!")
print(f"   Rows: {len(df)}")
print(f"   Columns: {len(df.columns)}")

print("\n" + "=" * 60)
print("STEP 2: Creating SqMiles column")
print("=" * 60)

if 'Acres' not in df.columns:
    print("ERROR: 'Acres' column not found!")
    print(f"Available columns: {df.columns.tolist()}")
    exit()

df['SqMiles'] = df['Acres'] * 0.0015625
print(f"SqMiles column created!")
print(f"   Range: {df['SqMiles'].min():.2f} - {df['SqMiles'].max():.2f} sq miles")

print("\n" + "=" * 60)
print("STEP 3: Creating Camping column")
print("=" * 60)

camping_cols = ['OtherCamping', 'TentCampers', 'RVCampers', 'BackcountryCampers']

missing_cols = [col for col in camping_cols if col not in df.columns]

if missing_cols:
    print(f"WARNING: These columns are missing: {missing_cols}")
    print(f"   Available columns: {df.columns.tolist()}")
    print("\n   Using only available camping columns...")
    
    available_cols = [col for col in camping_cols if col in df.columns]
    if available_cols:
        df['Camping'] = df[available_cols].sum(axis=1)
        print(f"Camping column created using: {available_cols}")
    else:
        print("No camping columns found! Creating empty Camping column.")
        df['Camping'] = 0
else:
    df['Camping'] = df[camping_cols].sum(axis=1)
    print(f"Camping column created using all 4 columns!")
    print(f"   Range: {df['Camping'].min():,} - {df['Camping'].max():,}")

print("\n" + "=" * 60)
print("STEP 4: Formatting columns with commas and zero decimals")
print("=" * 60)

df['SqMiles_Formatted'] = df['SqMiles'].apply(lambda x: f"{x:,.0f}")
df['Camping_Formatted'] = df['Camping'].apply(lambda x: f"{x:,.0f}")

df['SqMiles'] = df['SqMiles_Formatted']
df['Camping'] = df['Camping_Formatted']

df = df.drop(['SqMiles_Formatted', 'Camping_Formatted'], axis=1)

print("SqMiles formatted with commas and zero decimals")
print("Camping formatted with commas and zero decimals")

print("\nSample of formatted data:")
sample_cols = ['Acres', 'SqMiles', 'Camping']
if all(col in df.columns for col in sample_cols):
    print(df[sample_cols].head())

print("\n" + "=" * 60)
print("STEP 5: Saving processed dataset")
print("=" * 60)

required_cols = ['Reg', 'ParkName', 'DayVisits', 'OtherLodging', 'Acres', 'SqMiles', 'Camping']

available_cols = [col for col in required_cols if col in df.columns]

if not available_cols:
    print("ERROR: None of the required columns found!")
    print(f"Required columns: {required_cols}")
    print(f"Available columns: {df.columns.tolist()}")
    exit()

final_df = df[available_cols].copy()

print(f"Final dataset created with columns: {available_cols}")
print(f"   Rows: {len(final_df)}")
print(f"   Columns: {len(final_df.columns)}")

output_file = 'np_summary_processed.csv'
final_df.to_csv(output_file, index=False)
print(f"Dataset saved to: {output_file}")

print("\n" + "=" * 60)
print("PROCESSING COMPLETE!")
print("=" * 60)
print("\nLoaded np_summary.sas7bdat")
print("Added SqMiles column (Acres × 0.0015625)")
print("Added Camping column (sum of camping types)")
print("Formatted SqMiles and Camping with commas and zero decimals")
print("Saved with only: Reg, ParkName, DayVisits, OtherLodging, Acres, SqMiles, Camping")

print("\nOutput file generated:")
print(f"  - {output_file}")

print("\nFirst 5 rows of processed data:")
print(final_df.head())

print("\n" + "=" * 60)
print("PART 2 COMPLETE!")
print("=" * 60)