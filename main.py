from flask import Flask, render_template, request
from brain import FarmMind
from knowledge_base import agriculture_knowledge

app = Flask(__name__)
brain = FarmMind(agriculture_knowledge)


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    if request.method == "POST":
        question = request.form.get("question")
        answer = brain.answer(question)
    return render_template("dashboard.html", answer=answer)


if __name__ == "__main__":
    app.run(debug=True)
