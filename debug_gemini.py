"""Debug Gemini API connection with detailed error."""
import os
from dotenv import load_dotenv
import traceback

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEY')
print(f"API Key length: {len(api_key) if api_key else 0}")
print(f"API Key starts with: {api_key[:10] if api_key else 'N/A'}...")

try:
    import google.generativeai as genai
    genai.configure(api_key=api_key)
    
    print("\nListing available models...")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"  - {m.name}")
    
    print("\nTrying to generate content...")
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content('Say hello')
    print(f"Response: {response.text}")
    
except Exception as e:
    print(f"\nError type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    traceback.print_exc()
