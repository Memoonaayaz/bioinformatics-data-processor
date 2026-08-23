import requests

def fetch_ncbi(gene_name):
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term={gene_name}[gene]+AND+human[orgn]&retmode=json"
    try:
        response = requests.get(url , timeout=5)
        if response.status_code == 200:
            data = response.json()
            idlist = data['esearchresult']['idlist']
            if idlist:
                return {"found": True, "id": idlist[0]}
            else:
                return {"found": False, "reason": "gene not found"}
        else:
            return {"found": False, "reason": f"NCBI returned status {response.status_code}"}
    except(requests.exceptions.ConnectionError , requests.exceptions.Timeout):
        return {"found": False, "reason": "network error"}

def fetch_uniprot(gene_name):
    url = f"https://rest.uniprot.org/uniprotkb/search?query=gene:{gene_name}+AND+organism_id:9606&format=json"
    try:
        response = requests.get(url , timeout=20)
        if response.status_code == 200:
            data = response.json()
            results = data['results']
            if results:
                protein_name = results[0]['proteinDescription']['recommendedName']['fullName']['value']
                organism = results[0]['organism']['scientificName']
                length = results[0]['sequence']['length']
                return {"found": True, "protein_name": protein_name, "organism": organism, "length": length}
            else:
                return {"found": False , "reason": "protein not found"}
        else:
            return{"found": False, "reason": f"uniprot returned status code{response.status_code}"}
    except(requests.exceptions.ConnectionError , requests.exceptions.Timeout):
        return {"found": False, "reason": "network error"}    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    