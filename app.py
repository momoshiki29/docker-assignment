import hashlib
from flask import Flask, request, render_template_string
from redis import Redis

app = Flask(__name__)
db = Redis(host="redis", port=6379, decode_responses=True)

PAGE = """
<h1>Love Calculator</h1>
<form method="post">
  <input name="a" placeholder="Your name" required>
  <input name="b" placeholder="Their name" required>
  <button>Calculate</button>
</form>
{% if result %}<h2>{{ result }}</h2>{% endif %}
<h3>Recent results</h3>
<ul>{% for item in history %}<li>{{ item }}</li>{% endfor %}</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        a, b = request.form["a"].strip(), request.form["b"].strip()
        key = "".join(sorted([a.lower(), b.lower()]))
        score = int(hashlib.sha256(key.encode()).hexdigest(), 16) % 101
        result = f"{a} + {b} = {score}%"
        db.lpush("history", result)
    return render_template_string(PAGE, result=result, history=db.lrange("history", 0, 9))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
