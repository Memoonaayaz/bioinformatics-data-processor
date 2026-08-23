import requests
try:
    response = requests.get("https://rest.uniprot.org/uniprotkb/search?query=gene:TP53+AND+organism_id:9606&format=json", timeout=15)
    print(response.status_code)
except Exception as e:
    print("ERROR:", e)