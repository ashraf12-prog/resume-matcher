# 📄 Resume Matcher

Paste your resume and a job description to get a match score and a list of matched and missing keywords, so you can tailor your resume to each job.

## Features
- Match score from 0 to 100%
- Matched and missing keyword lists
- Works offline, no API key needed
- Unit tests for the matching logic

## Tech stack
Python, Streamlit, pytest

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
pytest
```

## Live demo
Add your Streamlit Cloud link here after deploying.

## Future improvements
- Upload PDF resumes
- Smarter matching with TF-IDF or an LLM
- Suggestions for rewriting weak bullet points
