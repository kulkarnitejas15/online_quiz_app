from flask import Flask, render_template, request

app = Flask(__name__)

quiz_questions = [
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Process Unit",
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Processor Utility"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "HTML", "C++", "Java"],
        "answer": "HTML"
    },
    {
        "question": "Which company developed Python?",
        "options": [
            "Google",
            "Microsoft",
            "Apple",
            "Python Software Foundation"
        ],
        "answer": "Python Software Foundation"
    },
    {
        "question": "Which protocol is used to access web pages?",
        "options": ["FTP", "SMTP", "HTTP", "SSH"],
        "answer": "HTTP"
    }
]

@app.route('/', methods=['GET', 'POST'])
def home():

    score = None

    if request.method == 'POST':

        score = 0

        for q in quiz_questions:

            selected = request.form.get(q["question"])

            if selected == q["answer"]:
                score += 1

    return render_template(
        'index.html',
        questions=quiz_questions,
        score=score
    )

if __name__ == '__main__':
    app.run(debug=True)