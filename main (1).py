import pandas as pd
import sqlite3

# ============================================================
# Part 1: Basic Filtering — planets.db
# ============================================================
conn1 = sqlite3.connect('planets.db')

# Step 1: planets with 0 moons
df_no_moons = pd.read_sql("""SELECT * FROM planets WHERE num_of_moons = 0;""", conn1)

# Step 2: planets whose name is exactly 7 letters long
df_name_seven = pd.read_sql("""SELECT name, mass FROM planets WHERE LENGTH(name) = 7;""", conn1)

# ============================================================
# Part 2: Advanced Filtering — planets.db
# ============================================================

# Step 3: name and mass for planets with mass <= 1.00
df_mass = pd.read_sql("""SELECT name, mass FROM planets WHERE mass <= 1.00;""", conn1)

# Step 4: planets with at least one moon AND mass < 1.00
df_mass_moon = pd.read_sql("""SELECT * FROM planets WHERE num_of_moons >= 1 AND mass < 1.00;""", conn1)

# Step 5: planets whose color contains "blue"
df_blue = pd.read_sql("""SELECT name, color FROM planets WHERE color LIKE '%blue%';""", conn1)

# ============================================================
# Part 3: Ordering and Limiting — dogs.db
# ============================================================
conn2 = sqlite3.connect('dogs.db')

# Step 6: hungry dogs sorted youngest to oldest
df_hungry = pd.read_sql("""SELECT name, age, breed FROM dogs WHERE hungry = 1 ORDER BY age ASC;""", conn2)

# Step 7: hungry dogs aged 2-7, alphabetical
df_hungry_ages = pd.read_sql("""SELECT name, age, hungry FROM dogs WHERE hungry = 1 AND age BETWEEN 2 AND 7 ORDER BY name ASC;""", conn2)

# Step 8: 4 oldest dogs, then sorted alphabetically by breed
df_4_oldest = pd.read_sql("""SELECT name, age, breed FROM dogs ORDER BY age DESC LIMIT 4;""", conn2)

# ============================================================
# Part 4: Aggregation — babe_ruth.db
# ============================================================
conn3 = sqlite3.connect('babe_ruth.db')

# Step 9: total number of years Babe Ruth played
df_ruth_years = pd.read_sql("""SELECT COUNT(year) AS total_years FROM babe_ruth_stats;""", conn3)

# Step 10: total career home runs
df_hr_total = pd.read_sql("""SELECT SUM(HR) AS total_HR FROM babe_ruth_stats;""", conn3)

# ============================================================
# Part 5: Grouping and Aggregation — babe_ruth.db
# ============================================================

# Step 11: years played per team
df_teams_years = pd.read_sql("""SELECT team, COUNT(year) AS number_years FROM babe_ruth_stats GROUP BY team;""", conn3)

# Step 12: teams where average at_bats > 200 (HAVING, not WHERE)
df_at_bats = pd.read_sql("""SELECT team, AVG(at_bats) AS average_at_bats FROM babe_ruth_stats GROUP BY team HAVING AVG(at_bats) > 200;""", conn3)

# Close the connections
conn1.close()
conn2.close()
conn3.close()
