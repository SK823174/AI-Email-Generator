import os
from flask import Flask, render_template_string, request
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)


app = Flask(__name__)


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Email Generator</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        body {
            font-family: Arial;
            background: #0f172a;
            color: white;
            margin: 0;
            padding: 0;
        }

        .container {
            width: 80%;
            max-width: 900px;
            margin: auto;
            padding: 40px;
        }

        h1 {
            text-align: center;
        }

        textarea {
            width: 100%;
            height: 180px;
            padding: 15px;
            border-radius: 10px;
            border: none;
            font-size: 16px;
            outline: none;
        }

        button {
            margin-top: 15px;
            padding: 12px 20px;
            border: none;
            border-radius: 10px;
            background: #2563eb;
            color: white;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #1d4ed8;
        }

        .output {
            margin-top: 30px;
            background: #1e293b;
            padding: 20px;
            border-radius: 10px;
            white-space: pre-wrap;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>✉️ AI Email Generator</h1>

    <form method="POST">
        <textarea name="prompt" placeholder="Write your email request..." required></textarea>
        <br>
        <button type="submit">Generate Email</button>
    </form>

    {% if result %}
        <div class="output">
            {{ result }}
        </div>
    {% endif %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        user_prompt = request.form.get("prompt")

        system_prompt = """
        You are a professional email writer.

        Always include:
        - Subject line
        - Greeting
        - Body
        - Closing

        Keep it professional and clean.
        """

        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1024
            )

            result = response.choices[0].message.content

        except Exception as e:
            result = f"Error: {str(e)}"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)


