USE student_db;

-- Baseline Query 1: Range query on final_score
SELECT *
FROM students
WHERE final_score BETWEEN 10 AND 15;

-- Baseline Query 2: Categorical filter
SELECT *
FROM students
WHERE internet = 'yes';

-- Baseline Query 3: Combined analytical query
SELECT *
FROM students
WHERE final_score BETWEEN 10 AND 15
AND internet = 'yes';

-- Baseline Query 4: Prefix-based query (school)
SELECT *
FROM students
WHERE school LIKE 'GP%';

-- Baseline Query 5: Full combined query (used for final comparison)
SELECT *
FROM students
WHERE final_score BETWEEN 10 AND 15
AND internet = 'yes'
AND school LIKE 'GP%';
