import pandas as pd

def process_drug_targets():
    try:
        # Read the CSV file
        print("Reading CSV file...")
        df = pd.read_csv("chemdiv20_smi_vote4_gene_symbol_output_entrez.csv")
        
        # Ensure the required columns exist
        required_columns = ['compound_id', 'EntrezID']
        if not all(col in df.columns for col in required_columns):
            raise ValueError("Missing required columns: compound_id or EntrezID")
        
        # Group by compound_id and collect Entrez IDs
        print("Processing drug targets...")
        drug_targets = {}
        for compound_id in df['compound_id'].unique():
            # Get all Entrez IDs for this drug
            entrez_ids = df[df['compound_id'] == compound_id]['EntrezID'].dropna().unique()
            # Drop missing values and convert to strings
            entrez_ids = [str(int(eid)) for eid in entrez_ids if pd.notna(eid)]
            if entrez_ids:  # Keep only valid Entrez IDs
                drug_targets[compound_id] = entrez_ids
        
        # Write the TXT file
        # output_file = "01.NSCLC_drug_targets_P1.txt"
        output_file = "chemdiv20_smi_vote4_gene_symbol_output_entrez_P1.txt"
        print(f"Writing results to {output_file}...")
        
        with open(output_file, 'w') as f:
            for compound_id, entrez_ids in drug_targets.items():
                # Join Entrez IDs with tabs
                entrez_str = '\t'.join(entrez_ids)
                # Write compound_id and Entrez IDs, separated by a tab
                f.write(f"{compound_id}\t{entrez_str}\n")
        
        # Print statistics
        print("\nProcessing complete!")
        print(f"Total drugs processed: {len(drug_targets)}")
        
        # Print the first few lines as examples
        print("\nFirst few lines of the output file:")
        with open(output_file, 'r') as f:
            for i, line in enumerate(f):
                if i < 5:  # Show the first 5 lines
                    print(line.strip())
                else:
                    break
                    
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    process_drug_targets()
