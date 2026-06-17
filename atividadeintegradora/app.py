from flask import Flask, render_template, request
from src.services.openai_client import OpenAIClient
from src.services.chat_service import ChatService

app = Flask(__name__)
chat_service = ChatService(OpenAIClient())

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    error = ""
    prompt = ""

    if request.method == "POST":
        prompt = request.form.get("prompt", "")
        try:
            answer = chat_service.ask(prompt)
        except Exception as exc:
            error = str(exc)

    return render_template(
        "index.html",
        answer=answer,
        error=error,
        prompt=prompt
    )

if __name__ == "__main__":
    app.run(debug=True)
