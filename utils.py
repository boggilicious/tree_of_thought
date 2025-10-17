import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Lade Umgebungsvariablen aus .env Datei
load_dotenv(override=True)



def call_llm(messages):
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    api_version = os.getenv("AZURE_OPENAI_API_VERSION")
    
    try:
        client = AzureOpenAI(
            api_key=api_key,
            azure_endpoint=endpoint,
            api_version=api_version
        )

        response = client.chat.completions.create(
            model=deployment,
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )
        
        return response
        
    except Exception as e:
        print(f"Fehler beim Aufruf des LLM: {e}")
        return None
