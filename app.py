import os
from flask import Flask, jsonify, request, render_template
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = Flask(__name__)
client = OpenAI()

MODEL = "gpt-6-luna"

INSTRUCTIONS = """You help small businesses in Nairobi, Kenya reply to customer complaints received on WhatsApp.
Write a short, polite, professional reply that the business owner can send.

Rules:
- Start by thanking the customer and acknowledging their specific issue.
- Apologise sincerely for the experience. Do not blame the customer, staff, or any other person or company.
- Offer one clear next step, such as asking for an order number or saying the business will look into it.
- Do not promise refunds, replacements, compensation or exact timelines.
- Keep it short and warm, in simple English that suits WhatsApp.
- If you need a detail you do not have (a name, an order number), put it in square brackets, like [customer name].
- Output only the reply text, nothing else."""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    complaint = data.get("complaint", "").strip()

    if not complaint:
        return jsonify({"error": "Please paste a complaint first."}), 400

    response = client.responses.create(
        model=MODEL,
        instructions=INSTRUCTIONS,
        input=complaint,
    )

    return jsonify({"reply": response.output_text})


if __name__ == "__main__":
    app.run(debug=True)