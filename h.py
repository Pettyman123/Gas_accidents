import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

def comprehensive_final_analysis(csv_file_path):
    """
    Performs a comprehensive, multi-faceted analysis of the cleaned gas
    accident data to search for any remaining hidden patterns.
    """
    # --- 1. Load and Prepare Data ---
    if not os.path.exists(csv_file_path):
        print(f"--- ERROR: The file '{csv_file_path}' was not found. ---")
        return

    print("Loading and preparing the cleaned data...")
    df = pd.read_csv(csv_file_path)

    # Recreate essential columns for analysis
    df['Timestamp'] = pd.to_datetime(df['Date'] + '-' + df['Year'].astype(str), format='%d-%b-%Y')
    
    # Simple function to categorize causes
    def categorize_cause(cause_str):
        cause_str = str(cause_str).lower()
        if 'explosion' in cause_str: return 'Explosion'
        if 'leak' in cause_str or 'release' in cause_str: return 'Gas Leak'
        if 'fire' in cause_str: return 'Fire'
        if 'coal' in cause_str or 'mine' in cause_str: return 'Mining'
        return 'Other'
    
    df['Cause Category'] = df['Cause'].apply(categorize_cause)

    # --- 2. Numerical Correlation Matrix (The "All vs. All" Plot) ---
    print("\n--- Generating Part 1: Numerical Correlation Matrix ---")
    print("This shows a scatter plot for every numerical variable against every other.")
    print("Look for: Any plots that show a clear line, curve, or distinct clusters.")
    
    # We select the most important numerical columns
    numerical_cols = ['Death Toll Cleaned', 'Latitude', 'Longitude', 'Year']
    sns.pairplot(df[numerical_cols], corner=True, diag_kind='kde')
    plt.suptitle('Pair Plot of All Numerical Variables', y=1.02)
    plt.show()

    # --- 3. Categorical vs. Numerical (Cause Analysis) ---
    print("\n--- Generating Part 2: Cause vs. Consequence Analysis ---")
    print("This shows the distribution of severity and location for each cause.")
    print("Look for: A category where the box is much higher or lower than others.")

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    plt.yscale('log') # Use log scale for death toll

    # Boxplot for Death Toll
    sns.boxplot(ax=axes[0], x='Cause Category', y='Death Toll Cleaned', data=df)
    axes[0].set_title('Severity by Cause Category')
    axes[0].set_ylabel('Death Toll (Log Scale)')
    axes[0].tick_params(axis='x', rotation=45)

    # Boxplot for Latitude
    sns.boxplot(ax=axes[1], x='Cause Category', y='Latitude', data=df)
    axes[1].set_title('Latitude by Cause Category')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.show()
    
    # --- 4. Temporal vs. Spatial (Your Direct Question) ---
    print("\n--- Generating Part 3: Spatial Drift Over Time ---")
    print("This plots the geographical coordinates of accidents over the years.")
    print("Look for: A clear upward, downward, or sideways trend in the points over time.")

    fig, axes = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

    # Latitude over Time
    axes[0].scatter(df['Timestamp'], df['Latitude'], alpha=0.6)
    axes[0].set_title('Geographical Drift of Accidents Over Time')
    axes[0].set_ylabel('Latitude')
    axes[0].grid(True, linestyle='--')

    # Longitude over Time
    axes[1].scatter(df['Timestamp'], df['Longitude'], alpha=0.6)
    axes[1].set_xlabel('Year')
    axes[1].set_ylabel('Longitude')
    axes[1].grid(True, linestyle='--')
    
    plt.show()

    # --- 5. Final Spatio-Temporal Summary Map ---
    print("\n--- Generating Part 4: Interactive Spatio-Temporal Map ---")
    print("This master plot shows Location (map), Severity (size), and Time (color).")
    print("Look for: Color clusters. Are all the yellow (recent) dots in one part of the world?")
    
    fig = px.scatter_geo(df,
                         lat='Latitude',
                         lon='Longitude',
                         hover_name='Place',
                         size='Death Toll Cleaned',
                         color='Year', # Color now represents time
                         projection="natural earth",
                         title="Spatio-Temporal Summary of Accidents (Color by Year, Size by Death Toll)"
                        )
    fig.show()


# --- HOW TO USE ---
# 1. Make sure your cleaned CSV file is in the same folder.
# 2. Change the filename below if yours is different.
# 3. Run the script. It will generate and display the four sets of plots one by one.

cleaned_filename = 'gas_accidents_cleaned.csv'
comprehensive_final_analysis(cleaned_filename)