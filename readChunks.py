import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib


################################################# READING AND MAKING CHUNKS AND SAVING THE EMBEDS IN embeddings.joblib #################################################
def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json = {

        "model" : "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"]
    return embedding

# a = create_embedding(["cat sat on the mat", "ronnie and martha are getting married"])
# print(a)

jsns = os.listdir("jsons")
chunk_list = list()
chunk_id = 0

for file in jsns:
    with open(f"jsons/{file}","r",encoding = "utf-8") as f:
        content = json.load(f)
    print(f"Creating Embeddings for {file}")    
    embeddings = create_embedding([c["text"] for c in content["chunks"]])

    for i,chunk in enumerate(content["chunks"]):
        chunk["chunk_id"] = chunk_id
        chunk["embedding"] = embeddings[i]
        chunk_list.append(chunk)
        chunk_id += 1

       
# print(chunk_list)
df = pd.DataFrame.from_records(chunk_list)
joblib.dump(df,"embeddings.joblib")
# print(df)
