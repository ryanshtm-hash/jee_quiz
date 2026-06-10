from flask import Flask, render_template, request

app = Flask(__name__)

ANSWERS = {
    "q1": "B",
    "q2": "C",
    "q3": "B",
    "q4": "C",
    "q5": "C",
    "q6": "B",
    "q7": "C",
    "q8": "B",
    "q9": "B",
    "q10": "B"
}

@app.route("/")
def home():
    return render_template("test.html")

@app.route("/submit", methods=["POST"])
def submit():
    score = 0

    for q, ans in ANSWERS.items():
        if request.form.get(q) == ans:
            score += 4

    return f"""
    <h1>🎉 Your Score: {score}/40</h1>
    <br>
    <a href="/">Try Again</a>
    """

if __name__ == "__main__":
    app.run(debug=True)