import os, json, random
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'movie-maestro-secret')

QUESTIONS_PATH = os.getenv('QUESTIONS_PATH', 'questions.json')


def load_questions():
    try:
        with open(QUESTIONS_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        # Only allow questions from these franchises
        allowed = {"Zootopia", "Ice Age", "Despicable Me", "The Incredibles", "Finding Nemo"}
        filtered = [q for q in data if q.get('franchise') in allowed]
        return filtered
    except Exception as e:
        print(f"Error loading questions: {e}")
        return []


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/start', methods=['POST'])
def start():
    age_str = request.form.get('age', '').strip()
    try:
        age = int(age_str)
    except ValueError:
        flash('Please enter a valid age.')
        return redirect(url_for('home'))

    if age < 15:
        return render_template('result.html', message='Sorry, you must be at least 15 years old to play.')

    qbank = load_questions()
    if len(qbank) < 10:
        return render_template('result.html', message='Not enough questions available. Please add at least 10 entries to questions.json.')

    # Sample 10 unique questions
    session['selected_indices'] = random.sample(list(range(len(qbank))), 10)
    session['round'] = 0
    session['score'] = 0
    return redirect(url_for('game'))


@app.route('/game', methods=['GET', 'POST'])
def game():
    qbank = load_questions()
    if 'selected_indices' not in session:
        return redirect(url_for('home'))

    rnd = session.get('round', 0)
    if rnd >= 10:
        return redirect(url_for('result'))

    idx = session['selected_indices'][rnd]
    question = qbank[idx]

    if request.method == 'POST':
        chosen = request.form.get('choice')
        if chosen == question.get('answer'):
            session['score'] = session.get('score', 0) + 1
            session['round'] = rnd + 1
            if session['round'] >= 10:
                return redirect(url_for('result'))
            return redirect(url_for('game'))
        else:
            return redirect(url_for('result'))

    return render_template('game.html', round_num=rnd+1, question=question['question'], choices=question['choices'])


@app.route('/result')
def result():
    score = session.get('score', 0)
    if score == 10:
        message = '🎉 Congratulations, Movie Maestro!'
    else:
        message = 'Better luck next time!'
    session.clear()
    return render_template('result.html', message=message)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)), debug=False)
