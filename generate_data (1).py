"""
Positive Deviance Analytics: Synthetic Refugee Dataset Generator
Author: Saif Ali
Generates a realistic synthetic dataset of Afghan refugee households in Pakistan
for Positive Deviance SQL analytics.
"""

import pandas as pd
import numpy as np

def generate_refugee_dataset(n_samples=1000, seed=42):
    """
    Generate synthetic refugee household data with realistic constraints
    and injected Positive Deviants.
    """
    np.random.seed(seed)

    # Base dataset
    data = {
        'household_id': range(1001, 1001 + n_samples),
        'settlement_type': np.random.choice(
            ['Refugee Village', 'Urban Informal', 'Peri-Urban'], 
            n_samples, 
            p=[0.4, 0.4, 0.2]
        ),
        'years_in_pakistan': np.random.randint(1, 25, n_samples),
        'household_size': np.random.randint(3, 12, n_samples),
        'monthly_income_pkr': np.random.exponential(scale=22000, size=n_samples).astype(int) + 12000,
        'aid_dependency_ratio': np.random.uniform(0.05, 0.95, n_samples).round(2),
        'has_internet': np.random.choice([0, 1], n_samples, p=[0.65, 0.35]),
        'female_literacy_rate': np.random.uniform(5, 95, n_samples).round(0).astype(int)
    }

    df = pd.DataFrame(data)

    # Apply realistic constraints based on settlement type and duration

    # Refugee Village + <5 years = highest constraint
    rv_new_mask = (df['settlement_type'] == 'Refugee Village') & (df['years_in_pakistan'] < 5)
    df.loc[rv_new_mask, 'monthly_income_pkr'] = np.random.randint(14000, 24000, size=rv_new_mask.sum())
    df.loc[rv_new_mask, 'aid_dependency_ratio'] = np.random.uniform(0.55, 0.92, rv_new_mask.sum()).round(2)
    df.loc[rv_new_mask, 'female_literacy_rate'] = np.random.randint(8, 35, rv_new_mask.sum())
    df.loc[rv_new_mask, 'has_internet'] = np.random.choice([0, 1], rv_new_mask.sum(), p=[0.78, 0.22])

    # Urban Informal + <5 years = moderate constraint
    ui_new_mask = (df['settlement_type'] == 'Urban Informal') & (df['years_in_pakistan'] < 5)
    df.loc[ui_new_mask, 'monthly_income_pkr'] = np.random.randint(20000, 38000, size=ui_new_mask.sum())
    df.loc[ui_new_mask, 'aid_dependency_ratio'] = np.random.uniform(0.35, 0.70, ui_new_mask.sum()).round(2)
    df.loc[ui_new_mask, 'female_literacy_rate'] = np.random.randint(20, 55, ui_new_mask.sum())

    # Longer-stay households (>10 years) = better integration
    long_mask = df['years_in_pakistan'] > 10
    df.loc[long_mask, 'monthly_income_pkr'] += np.random.randint(8000, 25000, size=long_mask.sum())
    df.loc[long_mask, 'aid_dependency_ratio'] = (df.loc[long_mask, 'aid_dependency_ratio'] * 0.6).round(2)
    df.loc[long_mask, 'female_literacy_rate'] = np.clip(
        df.loc[long_mask, 'female_literacy_rate'] + np.random.randint(15, 40, size=long_mask.sum()), 
        0, 100
    ).astype(int)
    df.loc[long_mask, 'has_internet'] = np.random.choice([0, 1], long_mask.sum(), p=[0.35, 0.65])

    # Inject Positive Deviants in high-constraint group
    rv_new_indices = df[rv_new_mask].index
    np.random.seed(123)
    pd_indices = np.random.choice(rv_new_indices, size=8, replace=False)

    df.loc[pd_indices, 'monthly_income_pkr'] = np.random.randint(62000, 92000, size=8)
    df.loc[pd_indices, 'female_literacy_rate'] = np.random.randint(78, 98, size=8)
    df.loc[pd_indices, 'aid_dependency_ratio'] = np.random.uniform(0.08, 0.25, size=8).round(2)
    df.loc[pd_indices, 'has_internet'] = [1, 1, 1, 1, 0, 0, 1, 0]

    return df


if __name__ == "__main__":
    df = generate_refugee_dataset()
    df.to_csv('refugee_households.csv', index=False)
    print(f"Generated {len(df)} refugee household records")
    print(f"Saved to refugee_households.csv")
