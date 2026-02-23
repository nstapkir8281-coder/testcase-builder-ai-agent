from openai import OpenAI
from openai import RateLimitError
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_openai(master_prompt):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=master_prompt
        )
        return response.output_text

    except RateLimitError:
        return (
            "❌ API quota exceeded.\n\n"
            "Please enable billing or add credits in your OpenAI account:\n"
            "https://platform.openai.com/account/billing"
        )

    except Exception as e:
        return f"Unexpected error occurred: {str(e)}"