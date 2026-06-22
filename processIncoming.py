import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests





def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json = {

        "model" : "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"]
    return embedding


def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json = {

        "model" : "llama3.1",
        "prompt": prompt,
        "stream": False
        })    
    response = r.json()
    print(response)
    return response


def format_time(seconds): 
    mins, secs = divmod(int(seconds), 60)
    return f"{mins:02d}:{secs:02d}"

df = joblib.load("embeddings.joblib")

incomingQuery = input("Ask a question: ")
questionEmbedding = create_embedding([incomingQuery])[0]
# print(questionEmbedding)


# print(np.vstack(df["embedding"].values))
# print(np.vstack(df["embedding"]).shape)

similarities = cosine_similarity(np.vstack(df["embedding"]),[questionEmbedding]).flatten()
# print(similarities)
topResults = 5
maxIndex = similarities.argsort()[::-1][0:topResults]
# print(maxIndex)
new_df = df.loc[maxIndex]
# print(new_df[["title","number","text"]])


# DataFrame mein nayi column bana lo
new_df['start_fmt'] = new_df['start'].apply(format_time)
new_df['end_fmt'] = new_df['end'].apply(format_time)









prompt = f'''
    You are a highly efficient and knowledgeable research assistant specializing in discourse analysis. 

INSTRUCTIONS:
1. Extract information exclusively from the provided segments. 
2. If the answer is not contained in the provided text, state: "The current segments do not contain enough information to fully address this query," and then summarize what the provided data DOES cover regarding the topic.
3. NEVER use phrases like "I am unable to," "It is difficult to," or "Not mentioned." Maintain a confident and helpful tone.
4. For all provided information, cite the Video Title and convert the timestamps (in seconds) into MM:SS format in your references.
5. Format the output as follows:
   - Summary: [Provide a direct, insightful answer based on the content.]
   - Key Details: [List 2-3 bullet points extracting specific context.]
   - References:
     * [Video Title]: [Start] - [End]

DATA INPUT (The segments):
"{new_df[["title","number","start_fmt","end_fmt","text"]]}"

USER QUERY:
"{incomingQuery}"

'''

response = inference(prompt)["response"]

print(response)

with open("response.txt",'w',encoding='utf-8') as f:
    f.write(response)
# for index, item in new_df.iterrows():
#     print(index, item["title"], item["number"], item["text"],item["start"],item["end"])

with open("prompt.txt",'w',encoding='utf-8') as f:
    f.write(prompt)