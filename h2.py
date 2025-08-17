import pandas as pd
import matplotlib.pyplot as plt

def analyze_by_space(csv_file_path):
    """
    Creates a 'spatial return map' by sorting events by latitude and
    plotting the severity of one event against the next.
    """
    try:
        df = pd.read_csv(csv_file_path)
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # Sort the data by a spatial variable, NOT by time
    print("Sorting data by Latitude...")
    df.sort_values(by='Latitude', inplace=True)
    df.reset_index(drop=True, inplace=True)

    time_series_column = 'Death Toll Cleaned'
    if time_series_column not in df.columns:
        print(f"Error: Required column '{time_series_column}' not found.")
        return
        
    spatial_series = df[time_series_column]

    if len(spatial_series) < 2:
        print("Not enough data points.")
        return

    # --- Create the Spatial Return Map ---
    x_n = spatial_series[:-1]      # Death Toll at location 'n'
    x_n_plus_1 = spatial_series[1:] # Death Toll at location 'n+1' (the next latitude)

    plt.figure(figsize=(8, 8))
    plt.scatter(x_n, x_n_plus_1, alpha=0.6)
    plt.title('Spatial Return Map (Data Sorted by Latitude)')
    plt.xlabel('Death Toll at Location "n"')
    plt.ylabel('Death Toll at Next Closest Location "n+1"')
    plt.grid(True)
    plt.show()

    print("\n--- How to Interpret This Plot ---")
    print("* If the points form a structure (line, curve, attractor): This would be a shocking discovery, suggesting a hidden GEOGRAPHICAL pattern in accident severity.")
    print("* If the points are randomly scattered: It suggests that the severity of an accident is independent of its geographical proximity to other accidents in this dataset.")


# --- HOW TO USE ---
cleaned_filename = 'gas_accidents_cleaned.csv'
analyze_by_space(cleaned_filename)