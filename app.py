from flask import Flask, render_template, request, jsonify
import anthropic
import os

app = Flask(__name__)
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/tailor", methods=["POST"])
def tailor():
    data = request.get_json()
    resume = data.get("resume", "").strip()
    job_description = data.get("job_description", "").strip()

    if not resume or not job_description:
        return jsonify({"error": "Both resume and job description are required."}), 400

    prompt = f"""You are an expert resume coach and ATS optimization specialist.

A user wants to tailor their resume for a specific job. Your job is to:
1. Analyze the job description and identify key skills, keywords, and requirements
2. Rewrite the resume's bullet points and summary to match the job description
3. Keep all facts truthful — only rephrase and reorder, never fabricate experience
4. Use strong action verbs and quantify achievements where possible
5. Ensure ATS (Applicant Tracking System) keywords from the job description are naturally incorporated
6. Return the full tailored resume, cleanly formatted

JOB DESCRIPTION:
{job_description}

ORIGINAL RESUME:
{resume}

Return the tailored resume only — no commentary, no preamble, just the resume content ready to copy-paste."""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )

    tailored = message.content[0].text
    return jsonify({"tailored_resume": tailored})

if __name__ == "__main__":
    app.run(debug=True)
