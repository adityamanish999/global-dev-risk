# Project Report: Global Development & Socio-Economic Risk Segmentation

## 1. Problem Understanding
The objective is to utilize macro-level indicators (child mortality, health expenditure, GDP, inflation, etc.) to identify vulnerable nations. By categorizing countries into distinct segments, we are able to provide data-driven recommendations for international aid and policy development.

## 2. Approach
1. **Data Cleaning**: Loaded demographic data. Duplicate rows and missing values were proactively dropped.
2. **Outlier Treatment**: Extensively processed outliers specifically targeting extreme values in Income, GDPP, and Child Mortality using the 5th and 95th percentiles. Handled negative inflation values by treating them as 0 to ensure logical constraints.
3. **Feature Engineering**: Designed critical insight estimators including `Development_Index`, `Trade_Balance`, and `Health_Impact_Ratio`.
4. **Segmentation**: Applied ordered business rules leveraging multi-condition CASE statements and Python `np.select()` logic to deterministically output risk classes.
5. **Dashboard Development**: Developed a high-end dynamic Streamlit application with premium CSS injection and Plotly Dark integrations. Implemented all filtrations using live backend logic against SQLite, bypassing Pandas entirely for operations.

## 3. Key Findings
*   **Child Mortality & Income Link (The Mortality Penalty)**: A severe inverse correlation exists between Income/GDPP and Child Mortality. 
*   **Health Expenditure**: High Risk Countries predominately map to regions experiencing severely low health expenditures, suggesting direct health funding is a prerequisite to resolving baseline longevity issues.
*   **Hyper-Inflation & Development Stagnation**: Inflation spikes overwhelmingly map to GDP traps; nations with systemic, unhandled hyper-inflation universally show stunted GDP per capita growth regardless of gross export counts.

## 4. Actionable Recommendations
1.  **Prioritize Direct Aid Allocation**: Focus immediate international funding on segments classified as "High Risk Country" and "Health Critical", primarily subsidizing foundational pediatric and broad healthcare access.
2.  **Economic Stabilization Interventions**: Instead of cash aid, dispatch policy advisors and macro-stabilization interventions to "High Inflation Risk" countries to repair currency devaluation systems.
3.  **Trade Support initiatives**: For the "Emerging Economy" tier, prioritize favorable regional trade agreements to lift economies out of bounds and push them toward the "Developed Nation" threshold.
