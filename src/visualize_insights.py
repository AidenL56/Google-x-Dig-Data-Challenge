import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading up the necessary libraries.
# I'm using seaborn for the charts because it looks better than standard matplotlib.
df_insights = pd.read_csv('../data/processed/final_campaign_insights.csv')

# I need to load the raw creative report here since I didn't process it in the previous step.
df_creative = pd.read_csv('../data/raw/Creative Performance Report - Sheet1.csv')

# Setting the visual theme.
sns.set_theme(style="whitegrid")

# --- CHART 1: THE EFFICIENCY LEADERBOARD (CPLU) ---
# Visualizing which channels are giving us the best "bang for our buck".
plt.figure(figsize=(12, 6))

# I'm sorting by CPLU (Cost Per Lifted User) ascending, because lower cost is better.
# Limiting to top 10 to keep the visualization clean.
top_efficiency = df_insights.sort_values('CPLU', ascending=True).head(10)

# Creating a combined label so the axis is readable (e.g., "Market - Channel").
top_efficiency['Label'] = top_efficiency['Market'] + " - " + top_efficiency['Channel']

sns.barplot(
    data=top_efficiency,
    x='CPLU',
    y='Label',
    palette='viridis' # Using viridis palette as it's colorblind-friendly and looks professional.
)

plt.title('Top 10 Most Efficient Channels (Cost Per Lifted User)', fontsize=15)
plt.xlabel('Cost to Acquire One Lifted User ($)', fontsize=12)
plt.ylabel('')

# Adding a reference line for our target KPI.
plt.axvline(x=1.0, color='r', linestyle='--', label='Target Efficiency ($1.00)')
plt.legend()
plt.tight_layout()

# Saving the output to the results directory.
plt.savefig('../results/chart_efficiency_leaderboard.png')
print("Generated: ../results/chart_efficiency_leaderboard.png")

# --- CHART 2: CREATIVE WARS (Life Hack vs. Grade Booster) ---
# Comparing how the different ad concepts performed.
# I'm filtering for the 18-24 age group to specifically analyze the student demographic.
students_creative = df_creative[df_creative['Age_Group'] == '18-24']

plt.figure(figsize=(10, 6))

# I'm using 'hue' here to separate the bars by Creative_Name for direct comparison.
sns.barplot(
    data=students_creative,
    x='Market',
    y='Point_Est_Consideration', # Plotting the Lift %
    hue='Creative_Name',
    palette='magma'
)

plt.title('Creative Battle: Which Ad Works for Students (18-24)?', fontsize=15)
plt.ylabel('Consideration Lift (%)', fontsize=12)
plt.tight_layout()
plt.savefig('../results/chart_creative_battle.png')
print("Generated: ../results/chart_creative_battle.png")