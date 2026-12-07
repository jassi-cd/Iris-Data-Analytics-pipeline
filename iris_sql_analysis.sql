-- ============================================================
--  Major Project 2 – SQL Analysis: Iris Flower Dataset
--  Author  : Student
--  Dataset : iris_cleaned.csv  (imported as table: iris)
-- ============================================================

-- PRE-REQUISITE (SQLite / MySQL / PostgreSQL):
--   Create table and import the cleaned CSV before running queries.
--
-- SQLite:
--   CREATE TABLE iris (
--       Id              INTEGER PRIMARY KEY AUTOINCREMENT,
--       SepalLengthCm   REAL,
--       SepalWidthCm    REAL,
--       PetalLengthCm   REAL,
--       PetalWidthCm    REAL,
--       Species         TEXT
--   );
--   .mode csv
--   .import iris_cleaned.csv iris   (skip header manually or use .headers on)

-- ============================================================
-- QUERY 1: View All Records
-- Question: What does the full dataset look like?
-- ============================================================
SELECT * FROM iris LIMIT 10;


-- ============================================================
-- QUERY 2: Total Number of Records
-- Question: How many flower samples exist in the dataset?
-- ============================================================
SELECT COUNT(*) AS TotalRecords FROM iris;


-- ============================================================
-- QUERY 3: Distinct Species
-- Question: Which unique species are present?
-- ============================================================
SELECT DISTINCT Species FROM iris ORDER BY Species;


-- ============================================================
-- QUERY 4: Count of Records per Species
-- Question: How many samples are there for each species?
-- ============================================================
SELECT
    Species,
    COUNT(*) AS SampleCount
FROM iris
GROUP BY Species
ORDER BY SampleCount DESC;


-- ============================================================
-- QUERY 5: Summary Statistics per Species
-- Question: What are the average measurements for each species?
-- ============================================================
SELECT
    Species,
    ROUND(AVG(SepalLengthCm), 2) AS Avg_SepalLength,
    ROUND(AVG(SepalWidthCm),  2) AS Avg_SepalWidth,
    ROUND(AVG(PetalLengthCm), 2) AS Avg_PetalLength,
    ROUND(AVG(PetalWidthCm),  2) AS Avg_PetalWidth
FROM iris
GROUP BY Species
ORDER BY Avg_PetalLength DESC;


-- ============================================================
-- QUERY 6: Min and Max of Each Feature
-- Question: What is the range of each measurement?
-- ============================================================
SELECT
    ROUND(MIN(SepalLengthCm), 2) AS Min_SepalLength,
    ROUND(MAX(SepalLengthCm), 2) AS Max_SepalLength,
    ROUND(MIN(SepalWidthCm),  2) AS Min_SepalWidth,
    ROUND(MAX(SepalWidthCm),  2) AS Max_SepalWidth,
    ROUND(MIN(PetalLengthCm), 2) AS Min_PetalLength,
    ROUND(MAX(PetalLengthCm), 2) AS Max_PetalLength,
    ROUND(MIN(PetalWidthCm),  2) AS Min_PetalWidth,
    ROUND(MAX(PetalWidthCm),  2) AS Max_PetalWidth
FROM iris;


-- ============================================================
-- QUERY 7: Filter – Large Petals (Petal Length > 5 cm)
-- Question: Which flowers have a petal length greater than 5 cm?
-- ============================================================
SELECT *
FROM iris
WHERE PetalLengthCm > 5.0
ORDER BY PetalLengthCm DESC;


-- ============================================================
-- QUERY 8: Filter – Setosa with Wide Sepals
-- Question: Which Iris-setosa flowers have a sepal width above average?
-- ============================================================
SELECT *
FROM iris
WHERE Species = 'Iris-setosa'
  AND SepalWidthCm > (SELECT AVG(SepalWidthCm) FROM iris WHERE Species = 'Iris-setosa')
ORDER BY SepalWidthCm DESC;


-- ============================================================
-- QUERY 9: Standard Deviation of Petal Length per Species
-- Question: Which species shows the most variability in petal length?
-- ============================================================
SELECT
    Species,
    ROUND(AVG(PetalLengthCm), 2)                                              AS Mean_PetalLength,
    ROUND(SQRT(AVG(PetalLengthCm * PetalLengthCm) -
               AVG(PetalLengthCm) * AVG(PetalLengthCm)), 4)                   AS StdDev_PetalLength
FROM iris
GROUP BY Species
ORDER BY StdDev_PetalLength DESC;


-- ============================================================
-- QUERY 10: HAVING – Species with Average Sepal Length > 6 cm
-- Question: Which species has an average sepal length above 6 cm?
-- ============================================================
SELECT
    Species,
    ROUND(AVG(SepalLengthCm), 2) AS Avg_SepalLength
FROM iris
GROUP BY Species
HAVING Avg_SepalLength > 6.0;


-- ============================================================
-- QUERY 11: ORDER BY – Top 10 Longest Petals
-- Question: Which flowers have the 10 longest petals overall?
-- ============================================================
SELECT
    Species,
    SepalLengthCm,
    PetalLengthCm,
    PetalWidthCm
FROM iris
ORDER BY PetalLengthCm DESC
LIMIT 10;


-- ============================================================
-- QUERY 12: CASE WHEN – Classify Petal Size into Categories
-- Question: Can we categorize flowers by petal size?
-- ============================================================
SELECT
    Species,
    PetalLengthCm,
    CASE
        WHEN PetalLengthCm < 2.0  THEN 'Small'
        WHEN PetalLengthCm < 4.5  THEN 'Medium'
        ELSE                           'Large'
    END AS PetalSizeCategory
FROM iris
ORDER BY PetalLengthCm;


-- ============================================================
-- QUERY 13: Count by Petal Size Category
-- Question: How many flowers fall into each petal size category?
-- ============================================================
SELECT
    CASE
        WHEN PetalLengthCm < 2.0 THEN 'Small'
        WHEN PetalLengthCm < 4.5 THEN 'Medium'
        ELSE                          'Large'
    END AS PetalSizeCategory,
    COUNT(*) AS Count
FROM iris
GROUP BY PetalSizeCategory
ORDER BY Count DESC;


-- ============================================================
-- QUERY 14: Sepal Area – Derived Metric
-- Question: Which species has the largest average sepal area?
-- ============================================================
SELECT
    Species,
    ROUND(AVG(SepalLengthCm * SepalWidthCm), 2) AS Avg_SepalArea_cm2,
    ROUND(AVG(PetalLengthCm * PetalWidthCm), 2) AS Avg_PetalArea_cm2
FROM iris
GROUP BY Species
ORDER BY Avg_PetalArea_cm2 DESC;


-- ============================================================
-- QUERY 15: Flowers Where All Measurements Are Above Their Species Average
-- Question: Which Virginica flowers are above-average in ALL measurements?
-- ============================================================
SELECT *
FROM iris i
WHERE Species = 'Iris-virginica'
  AND SepalLengthCm > (SELECT AVG(SepalLengthCm) FROM iris WHERE Species = 'Iris-virginica')
  AND SepalWidthCm  > (SELECT AVG(SepalWidthCm)  FROM iris WHERE Species = 'Iris-virginica')
  AND PetalLengthCm > (SELECT AVG(PetalLengthCm) FROM iris WHERE Species = 'Iris-virginica')
  AND PetalWidthCm  > (SELECT AVG(PetalWidthCm)  FROM iris WHERE Species = 'Iris-virginica')
ORDER BY PetalLengthCm DESC;

-- ============================================================
-- END OF SQL SCRIPT
-- ============================================================
