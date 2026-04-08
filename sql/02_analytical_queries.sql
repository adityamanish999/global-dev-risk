-- Analytical Queries

-- 1. Average income per segment
SELECT segment, AVG(income) AS avg_income
FROM country_stats
GROUP BY segment;

-- 2. Top 10 high-risk countries
SELECT country, child_mort, income, life_expec
FROM country_stats
WHERE segment = 'High Risk Country'
ORDER BY child_mort DESC, income ASC
LIMIT 10;

-- 3. Countries with highest inflation
SELECT country, inflation
FROM country_stats
ORDER BY inflation DESC
LIMIT 10;

-- 4. Countries with lowest GDP per capita
SELECT country, gdpp
FROM country_stats
ORDER BY gdpp ASC
LIMIT 10;

-- 5. Average life expectancy by segment
SELECT segment, AVG(life_expec) AS avg_life_expec
FROM country_stats
GROUP BY segment;

-- 6. Fertility rate comparison across segments
SELECT segment, AVG(total_fer) AS avg_fertility
FROM country_stats
GROUP BY segment;

-- 7. SQL Representation of Segmentation Logic
SELECT 
    country,
    child_mort, 
    income, 
    health, 
    inflation, 
    gdpp, 
    life_expec,
    CASE 
        WHEN child_mort > 80 AND income < 5000 THEN 'High Risk Country'
        WHEN health < 5 AND child_mort > 70 THEN 'Health Critical'
        WHEN inflation > 15 THEN 'High Inflation Risk'
        WHEN gdpp < 2000 THEN 'Low GDP Trap'
        WHEN income > 30000 AND life_expec > 78 THEN 'Developed Nation'
        WHEN income >= 8000 AND income <= 30000 THEN 'Emerging Economy'
        ELSE 'Other'
    END AS calculated_segment
FROM country_stats;
