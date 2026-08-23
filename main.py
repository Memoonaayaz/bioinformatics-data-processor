from fetcher import fetch_ncbi , fetch_uniprot
from validator import validate_gene_data
from reporter import write_json_report , write_text_summary
import time

gene_names = []
try:
    with open("genes.txt" , "r") as f:
        for line in f:
            gene_name = line.strip()
            gene_names.append(gene_name)
except FileNotFoundError:
    print("Error: genes.txt not found.")
    exit()
if not gene_names:
    print("Error: no genes found in genes.txt")
    exit()
        
results = []  
for gene_name in gene_names:
    print(f"Fetching {gene_name}...")
    ncbi_data = fetch_ncbi(gene_name)
    uniprot_data = fetch_uniprot(gene_name)
    validation = validate_gene_data(ncbi_data , uniprot_data)
    gene_result = {
        "gene" : gene_name,
        "ncbi" : ncbi_data,
        "uniprot" :uniprot_data,
        "status" : validation["status"]
    }
    results.append(gene_result)
    print("done.")
    time.sleep(2)

write_json_report(results, "gene_report.json")
write_text_summary(results, "gene_summary.txt")

