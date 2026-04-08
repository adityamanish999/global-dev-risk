# Global Development & Socio-Economic Risk Segmentation

This project segments countries based on demographic and socio-economic risk factors. Analysing key metrics allows international development organizations to strategically allocate financial aid.

## Requirements
*   Python 3.8+
*   Install dependencies via: `pip install -r requirements.txt`

## Folder Structure
*   `app/` - Contains the Streamlit dashboard application
*   `data/` - Holds clean exports and the SQLite database
*   `notebooks/` - Contains Data Cleaning scripts and Jupyter notebooks 
*   `sql/` - DDL and Analytical Query scripts

## Quick Start

1.  **Data Processing Pipeline**:
    Navigate to the `notebooks` directory and execute:
    ```bash
    python data_cleaning_script.py
    ```
    *(This script treats outliers, handles negative values, engineers new columns like `Development_Index`, performs the strict rule-based segmentation, and generates the SQLite database `database.sqlite`.)*

2.  **Launch the Interactive Dashboard**:
    From the root directory of the project, initialize the Streamlit app:
    ```bash
    streamlit run app/main.py
    ```

3.  **Explore SQL Analytics**:
    Navigate to `sql/` folder to review DDL definitions and analytical queries. You can execute `02_analytical_queries.sql` on the generated `data/database.sqlite` using any SQLite client.
