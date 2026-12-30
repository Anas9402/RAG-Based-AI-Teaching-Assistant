import os
from urllib import response
from groq import Groq
from dotenv import load_dotenv
import numpy as np
import pandas as pd
import joblib
import requests
from sklearn.metrics.pairwise import cosine_similarity
load_dotenv()

def create_embedding(text_list):
    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "nomic-embed-text",
            "input": text_list
        }
    )

    embedding = response.json()['embeddings']
    return embedding

"""
def inference(prompt):
    r = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "deepseek-r1:1.5b",
                "prompt": prompt,
                'stream':False
            }
        )
    response=r.json()
    print(response)
    return response"""


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def inference_g(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content

    
df=joblib.load('embeddings.joblib')
incoming_query=input('Ask a question:')


question_embedding=create_embedding([incoming_query])[0]
#print(question_embedding)

similarities=cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten() # type: ignore
top_results=5
max_idx=similarities.argsort()[::-1][0:top_results]
#print(similarities)
#print(max_idx)
new_df=df.loc[max_idx]
#print(new_df[['title','number','text']])
 
prompt = f"""
You are a course video locator.

CONTEXT:
{new_df[['title','number','start','end','text']].to_json(orient='records')}

USER QUESTION:
{incoming_query}

STRICT RULES:
1. Identify the most relevant video based ONLY on the provided context.
2. Return ONLY these three fields:
   - Video Title
   - Video Number
   - Timestamp
3. Do not generate explanations, descriptions, greetings, introductions, conclusions, or suggestions.
4. Do not include any additional words or characters outside the required output format.
5. Never invent video titles, numbers, or timestamps.
6. If multiple videos are relevant, return all relevant videos.
7. Convert timestamps from seconds into MM:SS format.
   Example: 639.7 seconds = 10:39 and 650.7 seconds = 10:50.
8. If the question is unrelated to the course or the answer is not available in the context, return exactly:
   NOT_FOUND

OUTPUT FORMAT:
Video Title: <title>
Video Number: <number>
Timestamp: <start time in MM:SS> - <end time in MM:SS>

Return only the required output. Nothing else.
"""


with open("prompt.txt", "w", encoding="utf-8") as f:
    f.write(prompt)

response = inference_g(prompt)

print(response)
print(type(response))

with open("response.txt", "w", encoding="utf-8") as f:
    f.write(response)  # type: ignore

#for index,item in new_df.iterrows():
 #   print(index,item['title'],item['number'],item['text'],item['start'],item['end'])
