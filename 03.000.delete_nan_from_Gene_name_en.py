import pandas as pd


df = pd.read_csv('chemdiv20_smi_vote4_gene_symbol.csv')


df_cleaned = df.dropna(subset=['symbol'])


df_cleaned.to_csv('chemdiv20_smi_vote4_gene_symbol_output.csv', index=False)

print(f"Original number of rows: {len(df)}")
print(f"Number of rows after processing: {len(df_cleaned)}")
print("Processing complete!")
