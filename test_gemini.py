import google.generativeai as genai
from config import GOOGLE_API_KEY

# Configure API
genai.configure(api_key=GOOGLE_API_KEY)

print("Available Gemini Models:")
print("-" * 50)

try:
    models = genai.list_models()
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            print(f"✓ {model.name}")
            print(f"  Display Name: {model.display_name}")
            print(f"  Supported: {model.supported_generation_methods}")
            print()
except Exception as e:
    print(f"Error: {e}")

print("\nTesting a simple generation...")
print("-" * 50)

# Try different model names
model_names = [
    "gemini-pro",
    "models/gemini-pro",
    "gemini-1.5-flash",
    "models/gemini-1.5-flash",
    "gemini-1.5-pro",
    "models/gemini-1.5-pro"
]

for model_name in model_names:
    try:
        print(f"\nTrying: {model_name}")
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Say hello")
        print(f"✓ SUCCESS: {model_name}")
        print(f"Response: {response.text}")
        break
    except Exception as e:
        print(f"✗ Failed: {str(e)[:100]}")