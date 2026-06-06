# Positive Deviance Analytics: Refugee Household Resilience in Pakistan

## Overview

This project applies **Positive Deviance (PD)** methodology using SQL analytics to identify outlier refugee households in Pakistan that are significantly outperforming their peers despite facing identical structural constraints. The framework demonstrates how data-driven policy identification can replace expensive top-down interventions with targeted, scalable behavioral insights.

## Context

Pakistan hosts approximately 1.6 million registered Afghan refugees, many living in high-constraint environments (Refugee Villages) with limited infrastructure, high aid dependency, and restricted economic opportunities. Traditional aid approaches distribute resources uniformly across settlements. This project asks: **What if we could programmatically identify the few households that are already breaking these constraints — and learn from them?**

## Dataset

**Source:** Synthetic dataset of 1,000 Afghan refugee households in Pakistan, constructed based on UNHCR socio-economic survey parameters and forced displacement survey data (FDS Pakistan 2024).

**Key Variables:**
- `household_id`: Unique identifier
- `settlement_type`: Refugee Village / Urban Informal / Peri-Urban
- `years_in_pakistan`: Duration of stay (proxy for integration level)
- `household_size`: Number of family members
- `monthly_income_pkr`: Household income in Pakistani Rupees
- `aid_dependency_ratio`: Proportion of survival dependent on external aid (0.0-1.0)
- `has_internet`: Digital connectivity binary (1=Yes, 0=No)
- `female_literacy_rate`: Percentage of literate women in household

## Methodology: Positive Deviance

Positive Deviance is a behavioral science approach that identifies outliers who succeed against the odds within resource-constrained environments. Rather than importing external solutions, PD finds solutions that already exist within the community.

**Peer Group Definition:** Refugee Village households with <5 years in Pakistan (high structural constraint)

**PD Criteria:**
- Income ≥ 2x peer group average
- Female literacy rate ≥ peer average + 30 percentage points

## SQL Architecture

The query uses:
- **Common Table Expressions (CTEs)** for peer group baseline calculation
- **Window Functions** for comparative analytics
- **JOIN operations** for outlier identification against peer benchmarks

See `positive_deviants.sql` for the full query.

## Key Findings

### Peer Group Baseline (High-Constraint Refugee Villages)
| Metric | Value |
|--------|-------|
| Total Households | 63 |
| Average Monthly Income | 25,919 PKR |
| Average Female Literacy | 29% |
| Average Aid Dependency | 68% |
| With Internet Access | 17 (27%) |

### Positive Deviants Identified: 8 Households

| household_id | years_in_pakistan | monthly_income_pkr | income_multiplier | female_literacy_rate | literacy_premium | has_internet | aid_dependency |
|-------------|-------------------|-------------------|-------------------|---------------------|-----------------|--------------|----------------|
| 1783 | 2 | 86,966 | 3.36x | 89% | +60 | No | 8% |
| 1729 | 3 | 86,947 | 3.35x | 89% | +60 | Yes | 22% |
| 1473 | 4 | 79,773 | 3.08x | 85% | +56 | Yes | 16% |
| 1333 | 1 | 73,418 | 2.83x | 85% | +56 | Yes | 13% |
| 1587 | 1 | 72,960 | 2.81x | 79% | +50 | Yes | 15% |
| 1376 | 2 | 70,447 | 2.72x | 96% | +67 | Yes | 20% |
| 1931 | 2 | 69,950 | 2.70x | 83% | +54 | No | 14% |
| 1745 | 2 | 65,316 | 2.52x | 95% | +66 | No | 23% |

## Policy Insight Interpretation

### The Analytical Narrative

The query successfully isolated 8 households from a high-constraint peer group of 63. Despite being newly arrived (<5 years) in Refugee Villages where the average monthly income stagnates at 25,919 PKR and female literacy hovers at 29%, these outliers generate 65,000–87,000 PKR while maintaining 79–96% female literacy rates.

**Critical observation:** 3 of 8 Positive Deviants (37.5%) have **no internet access**, suggesting their success strategies are not purely digital. This challenges assumptions that connectivity alone drives economic resilience.

### The Public Sector Next Step

Rather than deploying generic top-down aid to this settlement, this SQL output acts as an **automated compass** for field investigators. It tells them exactly which doors to knock on to study undocumented behavioral strategies — whether they involve:
- Informal cross-border trade networks
- Home-based micro-enterprises (carpet weaving, tailoring)
- Remittance optimization strategies
- Community savings cooperatives

These behaviors can then be codified and scaled across the settlement through targeted public initiatives, vocational training, and microfinance linkages.

## Technical Skills Demonstrated

- **SQL:** CTEs, Window Functions, JOINs, Aggregate Functions
- **Data Modeling:** Synthetic dataset construction with realistic constraints
- **Policy Analytics:** Translating technical outputs into governance recommendations
- **Database Management:** SQLite implementation

## Files

| File | Description |
|------|-------------|
| `refugee_households.csv` | Synthetic dataset (1,000 records) |
| `refugee_data.db` | SQLite database |
| `positive_deviants.sql` | Main analytical query |
| `generate_data.py` | Python script for dataset generation |
| `README.md` | This file |

## About the Author

**Saif Ali** | LL.B. (Hons), University of Sindh

This project applies legal-tech analytics to migration governance, combining socio-legal research methodology with data science tools. The framework is designed for public sector innovation contexts where resource constraints demand precision-targeted interventions over blanket approaches.

---
*Dataset is synthetic and constructed for analytical demonstration purposes. All parameters are informed by UNHCR Pakistan operational data and forced displacement surveys.*
