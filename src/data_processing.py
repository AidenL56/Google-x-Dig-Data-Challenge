import pandas as pd
from statsmodels.stats.proportion import proportions_ztest


def calculate_campaign_significance(input_file_path):

    # Load the CSV into a DataFrame
    try:
        brand_lift_dataframe = pd.read_csv(input_file_path)
        print(f"Successfully loaded data. Found {len(brand_lift_dataframe)} campaigns.")
    except FileNotFoundError:
        print(f"ERROR: The file '{input_file_path}' was not found. Please check the spelling.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred while loading: {e}")
        return None


    def run_z_test_on_row(current_row):
        try:
            # The challenge guide requires specific columns for the test
            # 'nobs' = Number of Observations (Total Sample Size)
            # 'count' = Number of Successes (People who said "Yes")

            # Group A: The Control Group (People who DID NOT see the ad)
            control_successes = current_row['Control_Consideration']
            control_total_people = current_row['Control_Responses']

            # Group B: The Exposed Group (People who SAW the ad)
            exposed_successes = current_row['Exposed_Consideration']
            exposed_total_people = current_row['Exposed_Responses']

            if control_total_people == 0 or exposed_total_people == 0:
                return None  # Return Nothing if data is bad

            # Prepare the lists required by the statsmodels library
            success_counts = [control_successes, exposed_successes]
            sample_sizes = [control_total_people, exposed_total_people]

            # Run the Z-Test
            # This calculates the probability that the difference is real vs. luck.
            # We only need the p-value (second variable returned), so we use _ for the first one.
            _, p_value = proportions_ztest(success_counts, sample_sizes)

            return p_value

        except Exception as error:
            print(f"ERROR: {error}")
            return None

    # Processing the Data
    try:

        # Z-test row by row
        brand_lift_dataframe['calculated_p_value'] = brand_lift_dataframe.apply(run_z_test_on_row, axis=1)

        # Filter: Keep only rows where p_value is less than 0.05
        significant_campaigns_dataframe = brand_lift_dataframe[brand_lift_dataframe['calculated_p_value'] < 0.05].copy()

        print(
            f"Analysis Complete. Found {len(significant_campaigns_dataframe)} significant campaigns out of {len(brand_lift_dataframe)}.")
        return significant_campaigns_dataframe

    except KeyError as e:
        print(f"ERROR: A required column name was missing in the CSV: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred during processing: {e}")
        return None

file_name = '../data/raw/Brand Lift Study Results - Sheet1.csv'
cleaned_data = calculate_campaign_significance(file_name)

if cleaned_data is not None:
    # Display Top 5
    print(cleaned_data[['Campaign_Name', 'Market', 'calculated_p_value']].head())


def merge_and_calculate_efficiency(significant_lift_df, campaign_file_path):

    try:
        # 1. Load the Historic Campaign Data
        df_campaign = pd.read_csv(campaign_file_path)
        print(f"Loaded {len(df_campaign)} weekly campaign records.")


        df_campaign_grouped = df_campaign.groupby(['Campaign_Name', 'Market', 'Channel']).agg({
            'Spend_USD': 'sum',
            'Reach': 'sum'
        }).reset_index()

        print(f"Aggregated into {len(df_campaign_grouped)} unique campaigns.")

        # CALCULATE ABSOLUTE LIFT
        # Absolute Lift = Exposed Rate - Control Rate
        significant_lift_df['Absolute_Lift'] = (
                significant_lift_df['Exposed_Rate'] - significant_lift_df['Control_Rate']
        )

        # We merge 'left' to keep our campaign spend data, attaching lift stats where they exist.
        merged_data = pd.merge(
            df_campaign_grouped,
            significant_lift_df,
            on=['Campaign_Name', 'Market', 'Channel'],
            how='inner'  # We use 'inner' to keep only campaigns that were significant
        )

        # 5. Calculate CPLU (Cost Per Lifted User)
        # Formula from Guide: Spend / (Reach * Absolute Lift)

        # First, calculate how many actual humans were influenced
        merged_data['Lifted_Users'] = merged_data['Reach'] * merged_data['Absolute_Lift']

        # Avoid division by zero errors
        merged_data = merged_data[merged_data['Lifted_Users'] > 0]

        # Calculate Cost Per Lifted User
        merged_data['CPLU'] = merged_data['Spend_USD'] / merged_data['Lifted_Users']

        print(f"Merge successful. Calculated efficiency for {len(merged_data)} campaigns.")
        return merged_data

    except Exception as e:
        print(f"Merge failed: {e}")
        return None

campaign_file = '../data/raw/Historic Campaign Data - Sheet1.csv'

final_results = merge_and_calculate_efficiency(cleaned_data, campaign_file)

if final_results is not None:
    # Sort by CPLU (Lowest is Best Efficiency)
    best_performing = final_results.sort_values(by='CPLU', ascending=True)

    print("\nTop 5 Most Efficient Campaigns (Lowest Cost Per Lifted User):")
    print(best_performing[['Campaign_Name', 'Market', 'Channel', 'CPLU', 'Spend_USD']].head())

    # Save to CSV so you can send it to your Marketing friend
    best_performing.to_csv('../data/processed/final_campaign_insights.csv', index=False)
    print("\nResults saved to '../data/processed/final_campaign_insights.csv'")