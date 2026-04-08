-- DDL for country_stats
CREATE TABLE IF NOT EXISTS country_stats (
    country TEXT PRIMARY KEY,
    child_mort REAL,
    exports REAL,
    health REAL,
    imports REAL,
    income REAL,
    inflation REAL,
    life_expec REAL,
    total_fer REAL,
    gdpp REAL,
    Development_Index REAL,
    Trade_Balance REAL,
    Health_Impact_Ratio REAL,
    segment TEXT
);
