from flask import Flask
app = Flask(__name__)

score = [0]

@app.route("/")
def home():
    return f"""
    <h1>CLICKER GAME</h1>
    <h2>Score: {score[0]}</h2>
    <a href="/click"><button style="font-size:40px;padding:20px;">CLICK ME!</button></a>
    <br><br>
    <a href="/reset">Reset</a>
    """

@app.route("/click")
def click():
    score[0] += 1
    return home()

@app.route("/reset")
def reset():
    score[0] = 0
    return home()
