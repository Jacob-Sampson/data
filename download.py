import requests
import pandas as pd

params = {
    "type": "File",
    "searchTerm": "encode-re2g thresholded",
    "output_type": "thresholded element gene links",
    "status": "released",
    "limit": "all",
    "format": "json",
    "field": [
        "accession",
        "biosample_ontology.term_name",
        "biosample_ontology.organ_slims",
        "biosample_ontology.classification",
        "aliases"
    ]
}

r = requests.get(
    "https://www.encodeproject.org/search/",
    params=params
)
r.raise_for_status()

df = pd.json_normalize(r.json()["@graph"])

df.to_csv("ENCODE_rE2G_metadata.tsv", sep="\t", index=False)
