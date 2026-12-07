from mygene import MyGeneInfo
import pandas as pd

def get_entrez_ids(gene_symbols):
    """
    Batch-retrieve Entrez IDs from gene symbols
    
    Args:
        gene_symbols (list): list of gene symbols
    
    Returns:
        dict: mapping from symbol to Entrez ID
    """
    print("Starting Entrez ID query...")
    
    # Create a MyGeneInfo object
    mg = MyGeneInfo()
    
    # Query Entrez IDs in batch
    results = mg.querymany(gene_symbols, 
                          scopes='symbol',
                          fields='entrezgene',
                          species='human',
                          returnall=True)
    
    # Create a symbol-to-Entrez-ID mapping dictionary
    symbol_to_entrez = {}
    
    # Process query results
    for r in results['out']:
        symbol = r['query']
        if 'entrezgene' in r:
            entrez_id = str(r['entrezgene'])
            symbol_to_entrez[symbol] = entrez_id
        else:
            print(f"Warning: Entrez ID not found for {symbol}")
            symbol_to_entrez[symbol] = ''
    
    return symbol_to_entrez

def main():
    try:
        # Read the input file
        print("Reading input file...")
        input_file = "chemdiv20_smi_vote4_gene_symbol_output.csv"
        df = pd.read_csv(input_file)
        
        # Ensure the symbol column exists
        if 'symbol' not in df.columns:
            raise ValueError("The input file does not contain a 'symbol' column")
        
        # Get all unique gene symbols
        gene_symbols = df['symbol'].unique().tolist()
        print(f"Found {len(gene_symbols)} unique gene symbols")
        
        # Get the Entrez ID mapping
        symbol_to_entrez = get_entrez_ids(gene_symbols)
        
        # Add the Entrez ID column
        df['EntrezID'] = df['symbol'].map(symbol_to_entrez)
        
        # Save the results
        output_file = "chemdiv20_smi_vote4_gene_symbol_output_entrez.csv"
        df.to_csv(output_file, index=False)
        print(f"\nResults saved to: {output_file}")
        
        # Print statistics
        total_genes = len(gene_symbols)
        mapped_genes = sum(1 for x in symbol_to_entrez.values() if x != '')
        print(f"\nStatistics:")
        print(f"Total genes: {total_genes}")
        print(f"Successfully mapped genes: {mapped_genes}")
        print(f"Unmapped genes: {total_genes - mapped_genes}")
        
        # Print a preview of the results
        print("\nResult preview:")
        print(df[['symbol', 'EntrezID']].head())
        
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
