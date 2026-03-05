# michal binek; solution
import pandas as pd
import re # regular expressions 

def add_virtual_column(df, rule, new_col):

    # validation - only letters and underscores in the name
    if not re.match(r'^[a-zA-Z_]+$', new_col):
        return pd.DataFrame()
    
    # rule for invalid characters - only letters, underscores, spaces, operators
    if not re.match(r'^[a-zA-Z_ \+\-\*\/]+$', rule):
        return pd.DataFrame()
        
    # validation - all columns mentioned in the rule actually exist in the df
    columns_in_rule = re.findall(r'[a-zA-Z_]+', rule) 
    for col in columns_in_rule:
        if col not in df.columns:
            return pd.DataFrame()
            
    # eval the expression and add the new column
    try:
        result_df = df.copy()
        result_df[new_col] = result_df.eval(rule) 
        return result_df
    except Exception:
        # return empty df
        return pd.DataFrame()