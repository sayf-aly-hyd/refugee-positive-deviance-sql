# Setup Guide: Positive Deviance SQL Project

## Step 1: Create a GitHub Repository
1. Go to https://github.com/new
2. Repository name: `refugee-positive-deviance-sql` (or similar)
3. Make it **Public** (admissions committees need to see it)
4. Add a README (you can replace it with our README.md)
5. Create repository

## Step 2: Upload Files
Upload these 5 files to your repository root:
- `README.md`
- `refugee_households.csv`
- `positive_deviants.sql`
- `generate_data.py`
- `refugee_data.db` (optional, but good to include)

## Step 3: Add a License (Recommended)
Add an open-source license like MIT to show professionalism.

## Step 4: Test the SQL Query
You can run the query using any SQLite tool:

**Option A: Online (Easiest)**
- Go to https://sqliteonline.com/
- Click "File" → "Open DB" → Select `refugee_data.db`
- Copy-paste the SQL from `positive_deviants.sql`
- Run it
- Screenshot the results for your records

**Option B: Local**
```bash
# Install sqlite3 (if not already installed)
# On Ubuntu/Debian:
sudo apt-get install sqlite3

# On Mac:
brew install sqlite3

# Run the query:
sqlite3 refugee_data.db < positive_deviants.sql
```

**Option C: Python**
```python
import sqlite3
import pandas as pd

conn = sqlite3.connect('refugee_data.db')
with open('positive_deviants.sql', 'r') as f:
    query = f.read()

results = pd.read_sql(query, conn)
print(results)
conn.close()
```

## Step 5: Add to Your Application

### In Your CV (under "Projects"):
```
Positive Deviance Analytics: Refugee Household Resilience (SQL)
- Built a synthetic dataset of 1,000 Afghan refugee households in Pakistan
- Used CTEs and Window Functions to programmatically identify Positive Deviants
- Framework demonstrates data-driven policy identification for migration governance
- GitHub: [your-github-link]
```

### In Your Motivation Letter (1-2 sentences):
```
To demonstrate the viability of behavioral analytics in migration governance, 
I developed an open-source SQL project that uses Common Table Expressions 
and Window Functions to programmatically identify 'Positive Deviants' — outlier 
refugee households significantly outperforming peers under identical structural 
constraints. This project illustrates my approach to combining database querying 
with agile policy-making to replace high-cost public interventions with 
data-driven, localized behavioral insights.
```

## What Makes This Project Strong for PIONEER

1. **Shows tech skills** → SQL, data modeling, database management
2. **Shows policy thinking** → Positive Deviance methodology, governance application
3. **Shows interdisciplinary bridge** → Law background + data analytics
4. **Shows initiative** → Self-built project, open-source, documented
5. **Shows domain expertise** → Refugee governance (your thesis topic)
6. **Differentiates you** → Most law applicants have zero technical projects

## Quick Stats to Mention
- 1,000 synthetic households
- 8 Positive Deviants identified from 63 high-constraint peers
- Income multipliers: 2.5x to 3.4x peer average
- 37.5% of deviants have NO internet — challenges digital-determinism assumptions
