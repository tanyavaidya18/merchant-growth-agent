from flask import Flask, jsonify, render_template

from agent import MerchantGrowthAgent

app = Flask(__name__)
agent = MerchantGrowthAgent()


@app.route("/")
def home():
    return render_template(
        "index.html",
        metrics=agent.metrics(),
        recommendations=agent.recommendations(),
        audit=agent.audit,
    )


@app.post("/api/analyze")
def analyze():
    return jsonify(agent.recommendations())


@app.post("/api/execute/<int:idx>")
def execute(idx):
    result = agent.execute(idx)
    return jsonify(result)


@app.post("/api/reset")
def reset():
    agent.reset()
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
