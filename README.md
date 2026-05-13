# 🩺 MedAssist AI – LLM-Powered Medical Recommendation System

![MedAssist AI](https://img.shields.io/badge/Status-Active-brightgreen.svg)
![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Flask](https://img.shields.io/badge/Framework-Flask-black.svg)
![Gemini](https://img.shields.io/badge/AI-Google_Gemini-orange.svg)

**MedAssist AI** is an advanced, generative AI-driven healthcare application. It replaces traditional rigid Machine Learning classification models with the power of the Google Gemini Large Language Model to perform natural, conversational symptom analysis and provide structured medical guidance.

---

## ✨ Key Features
*   **🗣️ Conversational Symptom Parsing:** Users can describe how they feel in natural language (e.g., "I have a pounding headache and chills").
*   **🧠 LLM Integration:** Powered by Google Gemini 2.5 Flash for rapid, accurate, and highly contextual medical triage.
*   **📊 Structured Output:** Automatically categorizes recommendations into Disease, Description, Precautions, Medications, Diet, and Workout.
*   **💻 Clean User Interface:** A responsive, modern Flask web interface built with HTML, CSS, and Bootstrap.

---

## 📂 Repository Structure

```plaintext
.
├── datasets/            # Legacy traditional ML datasets (CSV files)
├── models/              # Legacy saved ML models (.pkl)
├── static/              # CSS, JavaScript, and Image assets
├── templates/           # HTML Jinja2 templates (index.html, etc.)
├── main.py              # Main Flask application and Gemini API logic
├── requirements.txt     # Python dependencies
├── .gitignore           # Ignored files for clean version control
└── README.md            # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/devtripathi120605/MedAssist-AI.git
cd MedAssist-AI
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up the API Key
Open `main.py` and replace the placeholder API key with your own Google Gemini API key:
```python
API_KEY = "YOUR_GEMINI_API_KEY_HERE"
```

### 5. Run the Application
```bash
python main.py
```
*Navigate to `http://127.0.0.1:5000/` in your browser.*

---

## ⚠️ Disclaimer
*This system is intended for educational and assistive purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.*
