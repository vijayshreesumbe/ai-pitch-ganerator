from flask import Flask, render_template, request, redirect, url_for
import PyPDF2
import google.generativeai as genai

app = Flask(__name__)

# Configure Gemini (Google AI Studio API key)
genai.configure(api_key="AIzaSyBSxE7blw7gQrN-HvqHd6008FLvfZCEWhc")

def extract_text_from_pdf(file):
    """Extract all text from uploaded PDF file"""
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text

def analyze_pitch(text):
    """Send pitch deck text to Gemini for analysis"""
    model = genai.GenerativeModel("gemini-1.5-flash")  # or "gemini-1.5-pro"
    prompt = f"""
    You are a venture capitalist. Analyze this pitch deck and provide structured feedback:

    1. Problem
    2. Market Fit
    3. Product/Technology
    4. Financials
    5. Team
    6. Suggestions for Improvement

    ---
    Pitch Deck Content:
    {text}
    """
    response = model.generate_content(prompt)
    return response.text

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload_trial_samples", methods=["POST"])
def upload_file():
    if "trial_sample_file" not in request.files:
        return redirect(url_for("home"))

    file = request.files["trial_sample_file"]
    if file.filename == "":
        return redirect(url_for("home"))

    # Extract text from PDF
    pdf_text = extract_text_from_pdf(file)

    # Run AI analysis
    feedback = analyze_pitch(pdf_text)

    # Render results
    return render_template("result.html", feedback=feedback, title="Gemini AI Feedback")

if __name__ == "__main__":
    app.run(debug=True)
