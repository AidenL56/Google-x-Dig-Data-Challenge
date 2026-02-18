# Google Step Up Challenge: Powering Gemini Pro 🚀

This repository contains the **Data Science** submission for the Google Step Up Career Challenge ("Power Google’s Gemini Pro Breakthrough").

The code performs a statistical analysis of historic campaign data to determine the most efficient markets, channels, and creative strategies for acquiring student users for Gemini Pro.

## 📂 Project Structure

### 1. `data_processing.py` (The Engine)

This script handles the data cleaning, statistical validation, and metric calculation.

* **Significance Testing:** Uses `statsmodels` to run Z-tests on the *Brand Lift Study* data. It filters out any campaigns where the lift was not statistically significant (p-value > 0.05).
* **Data Aggregation:** Aggregates the weekly *Historic Campaign Data* into campaign-level totals.
* **The "Join":** Merges the spend data with the lift data using a composite key (Campaign + Market + Channel).
* **Efficiency Calculation:** Calculates the **Cost Per Lifted User (CPLU)** metric to identify the true efficiency of past spend.
* **Output:** Generates `final_campaign_insights.csv`.

### 2. `visualize_insights.py` (The Story)

This script generates the supporting data visualizations used in our strategy deck.

* **Efficiency Leaderboard:** A bar chart comparing CPLU across markets (identifying Egypt & Saudi Arabia as high-efficiency zones).
* **Creative Battle:** A comparison of the "Life Hack" vs. "Grade Booster" creative concepts, highlighting the ~10x lift performance of "Life Hack" among the 18-24 demographic.

## 🛠️ Libraries Used

The analysis utilizes standard industry data science libraries:

* `pandas`: For data manipulation and merging datasets.
* `statsmodels`: For calculating Z-scores and p-values (statistical significance).
* `seaborn` & `matplotlib`: For data visualization.

## 🚀 How to Run

1. Ensure the source CSV files (`Brand Lift Study Results`, `Historic Campaign Data`, `Creative Performance Report`) are in the root directory.
2. Run the processing script first:

   ```bash
   python data_processing.py
3. Run the visualization script to generate charts
