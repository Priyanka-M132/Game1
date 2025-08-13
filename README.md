
# Movie Maestro (Flask + Bootstrap)

A 10‑round multiple‑choice quiz about characters and stories from **Zootopia**, **Ice Age**, **Despicable Me**, **The Incredibles**, and **Finding Nemo**.

- Age gate: 15+
- Advance only on correct answers; one miss ends the run
- No question repeats in a game (10 sampled at start)

## Run locally
```bash
pip install -r requirements.txt
export FLASK_APP=app.py
flask run
```

## Deploy to Render
1. Push this folder to a new GitHub repo.
2. In Render: **New → Web Service**, connect your repo.
3. Settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Environment**: Python 3.x
4. Deploy. Your public URL will be available once the build finishes.

## Questions data
Edit `questions.json` to add/modify questions. Schema:
```json
{
  "franchise": "Zootopia",
  "question": "What is the rabbit police officer's name?",
  "choices": ["Judy Hopps", "Nick Wilde", "Bellwether", "Clawhauser"],
  "answer": "Judy Hopps"
}
```

*No scripts or long quotes included; all items are original trivia questions.*
