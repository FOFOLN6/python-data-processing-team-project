# Python Data Processing: Team Project

A five-person team project that uses Python and pandas to load, clean, transform and report on three SAS datasets: European tourism occupancy, U.S. national park visits and a 100,000-record customer database.

Completed as a team in the Business Analytics program at Seneca Polytechnic (BAN130, Python for Data Analysis).

## Team and Contributions

| Part | Task | Dataset | Contributor |
|---|---|---|---|
| 1 | Explore, filter and format data | EU tourism occupancy | **Liora (Fangfang) Lin** |
| 2 | Create and format calculated columns | U.S. national parks | Ayman Rahman |
| 3 | Categorize parks and build a frequency report with a bar chart | U.S. national parks | Emmanuelle Calixe Mbeleg |
| 4 | Multi-condition queries, sorting and currency formatting | Customers | Henry Truong |
| 5 | Rule-based categories (credit score bands, marital status) | Customers | Kristi Molle |

**Integration and final submission:** Liora (Fangfang) Lin

## What Each Part Does

**Part 1 – EU tourism occupancy (`part1_eu_occupancy_filtering.ipynb`)**
- Loads a SAS file of monthly nights spent in hotels, short-stay accommodation and campsites by EU country (4,785 rows)
- Decodes SAS byte strings into readable text
- Filters to 2016 (348 rows), formats the counts with thousand separators and removes the redundant country-code column

**Part 2 – National park columns (`part2_national_parks_columns.py`)**
- Converts park area from acres to square miles
- Adds a total camping column from four camper types
- Exports a cleaned CSV (`np_summary_processed.csv`)

**Part 3 – Park type report (`part3_park_type_report.ipynb`)**
- Decodes SAS text and maps park type codes (NP, NM, PRE, …) to readable categories: 63 monuments, 51 parks, 10 seashores, 8 preserves, 3 rivers
- Builds a frequency table and bar chart

**Part 4 – Customer queries (`part4_customer_queries.ipynb`)**
- Converts SAS date numbers into real dates
- Finds customers with no bank ID and a credit score above 700, sorted by income in dollar format
- Finds employed customers born before 1941

**Part 5 – Customer categories (`part5_customer_categories.ipynb`)**
- Groups 100,000 credit scores into bands (Excellent 750+, Good 700–749, Fair 650–699, Poor 550–649, Bad under 550), with missing scores kept as "unknown"
- Creates a readable marital status column from single-letter codes

## Data

| File | Description | Size |
|---|---|---|
| `eu_occ.sas7bdat` | Monthly tourism nights by EU country | 4,785 rows × 6 columns |
| `np_summary.sas7bdat` | Visits, camping and area of U.S. national parks | 135 rows × 10 columns |
| `customer.sas7bdat` | Course training dataset of customer records | 100,004 rows × 22 columns |

## Skills Practised

Reading SAS files with pandas · decoding byte strings · filtering with multiple conditions · calculated columns · rule-based categorization · date conversion · sorting · number and currency formatting · frequency reports · exporting to CSV · team collaboration with Git

## How to Run

```bash
pip install pandas matplotlib jupyter
python part2_national_parks_columns.py
jupyter notebook
```

Keep the `.sas7bdat` files in the same folder as the notebooks.
