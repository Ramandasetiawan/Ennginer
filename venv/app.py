from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Roadmap Jepang - Day 1 ok ganbate "

if __name__ == "__main__":
    app.run(debug=True)