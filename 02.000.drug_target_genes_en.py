# import pandas as pd

# def print_first_5_lines(file_path):
#     """Print the first 5 lines of a file"""
#     print(f"\nFirst 5 lines of {file_path}:")
#     with open(file_path, 'r') as f:
#         for i, line in enumerate(f):
#             if i < 5:
#                 print(line.strip())
#             else:
#                 break

# def create_chembl_gene_dict(mapping_file):
#     """Create a mapping dictionary from ChEMBL ID to gene name"""
#     chembl_to_gene = {}
#     with open(mapping_file, 'r') as f:
#         for line in f:
#             parts = line.strip().split('\t')
#             if len(parts) >= 3:
#                 entrez_id = parts[0]
#                 db_type = parts[1]
#                 db_id = parts[2]
                
#                 # Store the Entrez ID corresponding to each ChEMBL ID
#                 if db_type == 'ChEMBL':
#                     if db_id not in chembl_to_gene:
#                         chembl_to_gene[db_id] = {'entrez_id': entrez_id, 'gene_name': None}
#                 # Store the gene name
#                 elif db_type == 'Gene_Name':
#                     # Update all records that share the same Entrez ID
#                     for chembl_id in chembl_to_gene:
#                         if chembl_to_gene[chembl_id]['entrez_id'] == entrez_id:
#                             chembl_to_gene[chembl_id]['gene_name'] = db_id
    
#     return chembl_to_gene

# def main():
#     # File paths
#     mapping_file = "HUMAN_9606_idmapping.dat"
#     drug_target_file = "01.NSCLC_drug_target_filtered_10000nM.xlsx"
    
#     # Print the first 5 lines of both files
#     print_first_5_lines(mapping_file)
    
#     # Read the Excel file and print the first 5 rows
#     df = pd.read_excel(drug_target_file)
#     print(f"\nFirst 5 rows of {drug_target_file}:")
#     print(df.head())
    
#     # Create the ChEMBL-to-gene-name mapping
#     print("\nCreating ChEMBL to Gene Name mapping...")
#     chembl_to_gene = create_chembl_gene_dict(mapping_file)
    
#     # Add the Gene Name column
#     df['Gene_Name'] = df['target_chembl_id'].map(lambda x: chembl_to_gene.get(x, {}).get('gene_name', ''))
    
#     # Save the results
#     output_file = "01.NSCLC_drug_target_filtered_10000nM_with_genes.xlsx"
#     df.to_excel(output_file, index=False)
#     print(f"\nResults saved to {output_file}")
    
#     # Print statistics
#     total_targets = len(df['target_chembl_id'].unique())
#     mapped_targets = df['Gene_Name'].notna().sum()
#     print(f"\nMapping statistics:")
#     print(f"Total unique targets: {total_targets}")
#     print(f"Mapped targets: {mapped_targets}")
#     print(f"Unmapped targets: {total_targets - mapped_targets}")

# if __name__ == "__main__":
#     main()


import pandas as pd

def create_chembl_gene_dict(mapping_file):
    """Create a mapping dictionary from ChEMBL ID to gene name"""
    print("Creating mapping dictionary...")
    
    # Create two dictionaries
    chembl_to_entrez = {}  # Map ChEMBL ID to Entrez ID
    entrez_to_gene = {}    # Map Entrez ID to gene name
    
    with open(mapping_file, 'r') as f:
        for line in f:
            parts = line.strip().split('\t')
            if len(parts) >= 3:
                entrez_id = parts[0]
                db_type = parts[1]
                db_id = parts[2]
                
                if db_type == 'ChEMBL':
                    chembl_to_entrez[db_id] = entrez_id
                elif db_type == 'symbol':
                    entrez_to_gene[entrez_id] = db_id
    
    # Build the final ChEMBL-to-gene-name mapping
    chembl_to_gene = {}
    for chembl_id, entrez_id in chembl_to_entrez.items():
        if entrez_id in entrez_to_gene:
            chembl_to_gene[chembl_id] = entrez_to_gene[entrez_id]
    
    return chembl_to_gene

def main():
    # File paths
    mapping_file = "HUMAN_9606_idmapping.dat"
    # drug_target_file = "01.NSCLC_drug_target_filtered_10000nM.xlsx"
    #drug_target_file = "pred_result_vote4.csv"
    drug_target_file = "chemdiv20_smi_vote4.csv"
    
    # Print the first 5 lines of the mapping file
    print("\nFirst 5 lines of HUMAN_9606_idmapping.dat:")
    with open(mapping_file, 'r') as f:
        for i, line in enumerate(f):
            if i < 5:
                print(line.strip())
            else:
                break
    
    # Read the input file
    # df = pd.read_excel(drug_target_file)
    df = pd.read_csv(drug_target_file)
    print("\nFirst 5 rows of drug target file:")
    print(df.head())
    print(f"[{len(df)} rows x {len(df.columns)} columns]")
    
    # Create the ChEMBL-to-gene-name mapping
    print("\nCreating ChEMBL to Gene Name mapping...")
    chembl_to_gene = create_chembl_gene_dict(mapping_file)
    
    # Add the gene name column
    print("Adding Gene Name column...")
    df['symbol'] = df['target_chembl_id'].map(lambda x: chembl_to_gene.get(x, ''))
    
    # Save the results
    # output_file = "01.NSCLC_drug_target_filtered_10000nM_with_genes.xlsx"
    output_file = "chemdiv20_smi_vote4_gene_symbol.csv"
    df.to_csv(output_file, index=False)
    print(f"\nResults saved to {output_file}")
    
    # Print statistics
    total_targets = len(df['target_chembl_id'].unique())
    mapped_targets = df['symbol'].notna().sum()
    print(f"\nMapping statistics:")
    print(f"Total unique targets: {total_targets}")
    print(f"Mapped targets: {len([x for x in df['symbol'] if x != ''])}")
    print(f"Unmapped targets: {total_targets - len([x for x in df['symbol'] if x != ''])}")
    
    # Print the first few result rows for verification
    print("\nFirst few rows of result:")
    print(df[['target_chembl_id', 'symbol']].head())

if __name__ == "__main__":
    main()
