"""
Example script for loading pickle files from this dataset.

The pickle files contain pandas DataFrames with network metrics and 
NetworkX graph objects from molecular dynamics simulations.
"""

import pickle
import pandas as pd

# Example 1: Load network metrics
with open('data/large_system_diff_pull_force_frames13_41_51.pkl', 'rb') as f:
    all_results = pickle.load(f)

print("Data structure:", type(all_results))
print("Keys:", all_results.keys() if hasattr(all_results, 'keys') else "Not a dict")

# Example 2: Load stress-strain data
df_mechanical = pd.read_pickle('data/simulations_large_diff_pull_force/stress_strain_5seeds.pkl')
print("\nMechanical data columns:", df_mechanical.columns.tolist())
print("Shape:", df_mechanical.shape)
