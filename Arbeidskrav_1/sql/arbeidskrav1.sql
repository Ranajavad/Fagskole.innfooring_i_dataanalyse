-- =====================================================
-- ARBEIDSKRAV 1 - DATAANALYSE
-- SSB: Røyk, alkohol og andre rusmidler
-- =====================================================


-- =====================================================
-- 1. TABELL: DEMOGRAPHICS
-- =====================================================

CREATE TABLE demographics (
    demographic_id INTEGER PRIMARY KEY,
    year INTEGER,
    gender VARCHAR(50)
);


-- =====================================================
-- 2. TABELL: SURVEY RESULTS
-- =====================================================

CREATE TABLE survey_results (
    result_id INTEGER PRIMARY KEY,
    demographic_id INTEGER,
    indicator VARCHAR(150),
    category VARCHAR(100),
    percentage DECIMAL(5,2),

    FOREIGN KEY (demographic_id)
        REFERENCES demographics(demographic_id)
);


-- =====================================================
-- 3. DATA: DEMOGRAPHICS
-- =====================================================

INSERT INTO demographics (demographic_id, year, gender) VALUES
(1, 2024, 'Both sexes'),
(2, 2024, 'Males'),
(3, 2024, 'Females'),
(4, 2025, 'Both sexes'),
(5, 2025, 'Males'),
(6, 2025, 'Females');


-- =====================================================
-- 4. DATA: SURVEY RESULTS
-- =====================================================

INSERT INTO survey_results
(result_id, demographic_id, indicator, category, percentage)
VALUES

-- Alcohol and other drugs
(1, 1, 'Drinks alcohol weekly', 'Alcohol and other drugs', 34),
(2, 2, 'Drinks alcohol weekly', 'Alcohol and other drugs', 40),
(3, 3, 'Drinks alcohol weekly', 'Alcohol and other drugs', 28),
(4, 4, 'Drinks alcohol weekly', 'Alcohol and other drugs', 32),
(5, 5, 'Drinks alcohol weekly', 'Alcohol and other drugs', 37),
(6, 6, 'Drinks alcohol weekly', 'Alcohol and other drugs', 27),

(7, 1, 'Drinks six or more alcohol units on one occasion', 'Alcohol and other drugs', 5),
(8, 2, 'Drinks six or more alcohol units on one occasion', 'Alcohol and other drugs', 8),
(9, 3, 'Drinks six or more alcohol units on one occasion', 'Alcohol and other drugs', 3),
(10, 4, 'Drinks six or more alcohol units on one occasion', 'Alcohol and other drugs', 5),
(11, 5, 'Drinks six or more alcohol units on one occasion', 'Alcohol and other drugs', 7),
(12, 6, 'Drinks six or more alcohol units on one occasion', 'Alcohol and other drugs', 3),

(13, 1, 'Used cannabis last 12 months', 'Alcohol and other drugs', 7),
(14, 2, 'Used cannabis last 12 months', 'Alcohol and other drugs', 9),
(15, 3, 'Used cannabis last 12 months', 'Alcohol and other drugs', 4),
(16, 4, 'Used cannabis last 12 months', 'Alcohol and other drugs', 6),
(17, 5, 'Used cannabis last 12 months', 'Alcohol and other drugs', 7),
(18, 6, 'Used cannabis last 12 months', 'Alcohol and other drugs', 4),

-- Tobacco and snus
(19, 1, 'Daily smokers', 'Tobacco and snus', 8),
(20, 2, 'Daily smokers', 'Tobacco and snus', 8),
(21, 3, 'Daily smokers', 'Tobacco and snus', 8),
(22, 4, 'Daily smokers', 'Tobacco and snus', 7),
(23, 5, 'Daily smokers', 'Tobacco and snus', 7),
(24, 6, 'Daily smokers', 'Tobacco and snus', 7),

(25, 1, 'Daily users of snus', 'Tobacco and snus', 15),
(26, 2, 'Daily users of snus', 'Tobacco and snus', 21),
(27, 3, 'Daily users of snus', 'Tobacco and snus', 10),
(28, 4, 'Daily users of snus', 'Tobacco and snus', 16),
(29, 5, 'Daily users of snus', 'Tobacco and snus', 21),
(30, 6, 'Daily users of snus', 'Tobacco and snus', 11);


-- =====================================================
-- 5. INNER JOIN
-- =====================================================

SELECT
    d.year,
    d.gender,
    s.category,
    s.indicator,
    s.percentage
FROM demographics AS d
INNER JOIN survey_results AS s
    ON d.demographic_id = s.demographic_id
ORDER BY d.year, d.gender, s.category, s.indicator;


-- =====================================================
-- 6. LEFT OUTER JOIN
-- =====================================================

SELECT
    d.year,
    d.gender,
    s.indicator,
    s.percentage
FROM demographics AS d
LEFT OUTER JOIN survey_results AS s
    ON d.demographic_id = s.demographic_id
ORDER BY d.year, d.gender, s.indicator;