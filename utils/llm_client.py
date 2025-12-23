import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    # Updated to a current supported model
    def __init__(self, model_name="llama-3.3-70b-versatile"):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.model = model_name

    def get_completion(self, prompt, system_message="You are a helpful HR Assistant."):
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": prompt}
                ],
                model=self.model,
                temperature=0.1, # Low temperature for consistent classification
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            return f"LLM_ERROR: {str(e)}"