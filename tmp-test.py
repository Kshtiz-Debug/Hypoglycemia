import os
import google.generativeai as genai
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-2.5-flash")
try:
    resp = model.generate_content("hello")
    print("SUCCESS", resp.text)
except Exception as e:
    print("FAILED", str(e))
