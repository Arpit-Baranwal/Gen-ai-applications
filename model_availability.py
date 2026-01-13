import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GENAI_API_KEY"))

print("Available models that support generateContent:")
print("=" * 50)

for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f" {m.name}")
        print(f"   Description: {m.description}")
        print(f"   Methods: {m.supported_generation_methods}")
        print()