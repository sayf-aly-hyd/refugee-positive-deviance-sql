-- ============================================================
-- Positive Deviance Analytics: Refugee Household Resilience
-- Author: Saif Ali
-- Description: Identifies outlier households outperforming peers
--              under identical structural constraints
-- Database: SQLite
-- ============================================================

-- Peer Group Definition:
--   Settlement Type: 'Refugee Village' (highest structural constraint)
--   Years in Pakistan: < 5 (recently arrived, limited integration)
--
-- Positive Deviant Criteria:
--   1. Monthly Income >= 2x peer group average
--   2. Female Literacy Rate >= peer average + 30 percentage points

WITH PeerGroupAverages AS (
    -- Step 1: Calculate baseline performance metrics for high-constraint peer group
    SELECT 
        settlement_type,
        AVG(monthly_income_pkr) AS avg_peer_income,
        AVG(female_literacy_rate) AS avg_peer_literacy,
        COUNT(*) AS peer_group_size
    FROM refugee_households
    WHERE years_in_pakistan < 5 
      AND settlement_type = 'Refugee Village'
    GROUP BY settlement_type
)

-- Step 2: Identify Positive Deviants who break structural limitations
SELECT 
    r.household_id,
    r.settlement_type,
    r.years_in_pakistan,
    r.household_size,
    r.monthly_income_pkr,
    ROUND(p.avg_peer_income, 0) AS regional_peer_avg_income,
    r.female_literacy_rate,
    ROUND(p.avg_peer_literacy, 0) AS regional_peer_avg_literacy,
    r.aid_dependency_ratio,
    r.has_internet,
    -- Performance metrics: how much they outperform peers
    ROUND((r.monthly_income_pkr / p.avg_peer_income), 2) AS income_multiplier,
    ROUND((r.female_literacy_rate - p.avg_peer_literacy), 0) AS literacy_premium
FROM refugee_households r
JOIN PeerGroupAverages p ON r.settlement_type = p.settlement_type
WHERE r.years_in_pakistan < 5
  AND r.settlement_type = 'Refugee Village'
  -- PD Filter: Structural outperformers
  AND r.monthly_income_pkr >= (p.avg_peer_income * 2)
  AND r.female_literacy_rate >= (p.avg_peer_literacy + 30)
ORDER BY r.monthly_income_pkr DESC;
