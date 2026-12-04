#Standardizing the columns by removing the unnecessary spaces and adding _ instead of space
def standardize_columns(df):
    for col in df.columns:
        new_col = col.strip().lower()
        if ' ' in new_col:
            new_col = new_col.replace(' ','_')
        df = df.withColumnRenamed(col,new_col)
    return df