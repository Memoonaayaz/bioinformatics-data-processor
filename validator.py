def validate_gene_data(ncbi_result, uniprot_result):
    if ncbi_result["found"] and uniprot_result["found"]:
        return{"status": "success", "reason": "both sources found data"}
    elif ncbi_result["found"] or uniprot_result["found"]:
        return{"status": "partial", "reason": "one sourse found data"}
    else:
        return{"status": "failed", "reason" : "no data found"}
        