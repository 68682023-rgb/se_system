from flask import Flask, render_template, request

app = Flask(__name__)

# Quiz questions
quiz_data = [
    {
        "question": "What is the capital of France?",
        "options": ["Paris", "Rome", "Berlin", "Madrid"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Jupiter", "Venus"],
        "answer": "Mars"
    },
    {
        "question": "Who wrote 'Harry Potter'?",
        "options": ["J.K. Rowling", "Stephen King", "Mark Twain", "Lewis Carroll"],
        "answer": "J.K. Rowling"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz():
    score = None
    if request.method == "POST":
        score = 0
        for i in range(len(quiz_data)):
            user_answer = request.form.get(f"q{i}")
            if user_answer == quiz_data[i]["answer"]:
                score += 1

    return render_template("index.html", quiz_data=quiz_data, score=score)

if __name__ == "__main__":
    app.run(debug=True)
  
