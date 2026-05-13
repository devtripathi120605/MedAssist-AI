import os
import json
import re
from flask import Flask, request, render_template

# ==========================================
# IMPORTANT: PASTE YOUR GEMINI API KEY HERE
# ==========================================
API_KEY = "AIzaSyB8IvsHVjHxi2PzdE10TnBwuUhF_g4vXo8"

# Try to import google.generativeai, but handle if it's not installed yet
try:
    import google.generativeai as genai
    genai.configure(api_key=API_KEY)
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

# flask app
app = Flask(__name__)

# ============================================================
# LLM Prediction function
# ============================================================
def get_llm_recommendation(symptoms):
    if not HAS_GENAI:
        raise Exception("The google-generativeai package is not installed.")
        
    if API_KEY == "YOUR_API_KEY_HERE":
        raise Exception("API Key is missing. Please edit main.py and paste your Google Gemini API Key.")

    # Use the fastest model for standard text generation
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert AI Medical Assistant.
    A patient has reported the following symptoms: {symptoms}.
    
    Based on these symptoms, predict the most likely disease.
    Provide the response strictly as a JSON object with the following keys:
    - "disease": The name of the predicted disease (string)
    - "description": A short description of the disease (string)
    - "precautions": A list of 4 precautions the patient should take (list of strings)
    - "medications": A list of 4 recommended medications (list of strings)
    - "diet": A list of 4 dietary recommendations (list of strings)
    - "workout": A list of 4 workout/exercise recommendations (list of strings)

    Ensure the output is valid JSON and nothing else. Do not use markdown code blocks.
    """
    
    response = model.generate_content(prompt)
    
    # Clean up the response to extract just the JSON
    text = response.text.strip()
    text = re.sub(r'^```json\n?', '', text)
    text = re.sub(r'^```\n?', '', text)
    text = re.sub(r'```$', '', text)
    
    data = json.loads(text)
    return data

# creating routes========================================

@app.route("/")
def index():
    return render_template("index.html")

# Define a route for the home page
@app.route('/predict', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        symptoms = request.form.get('symptoms')
        print(f"User inputted symptoms: {symptoms}")
        
        if not symptoms or symptoms.strip() == "" or symptoms == "Symptoms":
            message = "Please write your symptoms."
            return render_template('index.html', message=message)
        
        try:
            # Get the structured JSON response from the LLM
            llm_data = get_llm_recommendation(symptoms)
            
            predicted_disease = llm_data.get("disease", "Unknown Disease")
            dis_des = llm_data.get("description", "No description available.")
            my_precautions = llm_data.get("precautions", [])
            medications = llm_data.get("medications", [])
            rec_diet = llm_data.get("diet", [])
            workout = llm_data.get("workout", [])
            
            return render_template('index.html', 
                                   predicted_disease=predicted_disease, 
                                   dis_des=dis_des,
                                   my_precautions=my_precautions, 
                                   medications=medications, 
                                   my_diet=rec_diet,
                                   workout=workout)
                                   
        except Exception as e:
            # If the API key is missing or something goes wrong, show the error
            message = f"Error: {str(e)}"
            return render_template('index.html', message=message)

    return render_template('index.html')


# about view funtion and path
@app.route('/about')
def about():
    return render_template("about.html")

# contact view funtion and path
@app.route('/contact')
def contact():
    return render_template("contact.html")

# developer view funtion and path
@app.route('/developer')
def developer():
    return render_template("developer.html")

# about view funtion and path
@app.route('/blog')
def blog():
    return render_template("blog.html")


if __name__ == '__main__':
    app.run(debug=True)