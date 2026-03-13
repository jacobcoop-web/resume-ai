# ResumeAI — AI Resume Tailor

An AI-powered web app that rewrites your resume to match any job description. Built with Flask + Anthropic Claude API.

---

## Setup (Run Locally)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key
```bash
export ANTHROPIC_API_KEY="your-key-here"
```
Get your key at: https://console.anthropic.com

### 3. Run the app
```bash
python app.py
```

Then open http://localhost:5000 in your browser.

---

## Deploy to Render (Free Hosting)

1. Push this folder to a GitHub repo
2. Go to https://render.com and create a free account
3. Click "New Web Service" → connect your GitHub repo
4. Set these settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Add environment variable:
   - Key: `ANTHROPIC_API_KEY`
   - Value: your Anthropic API key
6. Click Deploy — your app will be live at a `.onrender.com` URL

---

## Project Structure

```
resume-tailor/
├── app.py              # Flask backend + Claude API
├── requirements.txt    # Python dependencies
├── Procfile            # For Render deployment
├── README.md
└── templates/
    └── index.html      # Frontend (HTML + CSS + JS)
```

---

## How It Works

1. User pastes their resume + a job description
2. Flask sends both to Claude via the Anthropic API
3. Claude rewrites the resume bullets to match the job
4. The tailored resume is returned and displayed instantly

---

## Adding a Paywall (Stripe) — Coming Next

To charge per use, you'll add:
- Stripe Checkout for payment
- A usage counter stored in a database
- A "credits" system — users buy 5 tailors for $5

Let me know when you're ready for this step!
