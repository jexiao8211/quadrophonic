"""
Normalization utilities for pose data.

This module provides functions for converting absolute coordinates to relative
coordinates, which are useful for event detection algorithms.
"""

import pandas as pd


def paw_to_relative_position(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert paw coordinates to relative position coordinates.
    
    Processes all combinations of scorers and individuals in the DataFrame.
    """
    # Create new dataframe with same structure as original, including relative positions as new bodyparts
    # Start with a copy of the original data
    df_with_rel = df.copy()

    scorers = df.columns.get_level_values(0).unique()
    individuals = df.columns.get_level_values(1).unique()

    front_paws = ['front_left_paw', 'front_right_paw']
    back_paws = ['back_left_paw', 'back_right_paw']
    front_ref = 'back_base'
    back_ref = 'tail_base'

    for scorer in scorers:
        for individual in individuals:
            try:
                back_base_x = df[(scorer, individual, front_ref, 'x')]
                back_base_y = df[(scorer, individual, front_ref, 'y')]
                tail_base_x = df[(scorer, individual, back_ref, 'x')]
                tail_base_y = df[(scorer, individual, back_ref, 'y')]

                # Calculate relative positions for front paws (relative to back_base)
                for paw in front_paws:
                    paw_x = df[(scorer, individual, paw, 'x')]
                    paw_y = df[(scorer, individual, paw, 'y')]
                    
                    rel_bodypart = f'{paw}_rel'
                    
                    df_with_rel[(scorer, individual, rel_bodypart, 'x')] = paw_x - back_base_x
                    df_with_rel[(scorer, individual, rel_bodypart, 'y')] = paw_y - back_base_y
                    df_with_rel[(scorer, individual, rel_bodypart, 'likelihood')] = df_with_rel[(scorer, individual, paw, 'likelihood')]

                # Calculate relative positions for back paws (relative to tail_base)
                for paw in back_paws:
                    paw_x = df[(scorer, individual, paw, 'x')]
                    paw_y = df[(scorer, individual, paw, 'y')]
                    
                    # Create new bodypart name for relative position
                    rel_bodypart = f'{paw}_rel'
                    
                    # Add relative x and y coordinates with same MultiIndex structure
                    df_with_rel[(scorer, individual, rel_bodypart, 'x')] = paw_x - tail_base_x
                    df_with_rel[(scorer, individual, rel_bodypart, 'y')] = paw_y - tail_base_y
                    # Set likelihood to same as original paw
                    df_with_rel[(scorer, individual, rel_bodypart, 'likelihood')] = df_with_rel[(scorer, individual, paw, 'likelihood')]
            except (KeyError, IndexError):
                # Skip if this (scorer, individual) combination doesn't have required bodyparts
                continue

    # Sort columns lexicographically to maintain proper MultiIndex order
    df_with_rel = df_with_rel.sort_index(axis=1)

    print("Dataframe with relative positions created:")
    print(f"Original shape: {df.shape}")
    print(f"New shape: {df_with_rel.shape}")
    print(f"\nNew bodyparts added:")
    new_bodyparts = [bp for bp in df_with_rel.columns.get_level_values(2).unique() 
                    if bp not in df.columns.get_level_values(2).unique()]
    print(new_bodyparts)
    
    return df_with_rel