from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def addition():
    result = ""

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        result = num1 + num2

    return f"""
    <h2>Python Addition Calculator</h2>

    <form method="POST">
        Enter First Number:
        <input type="number" name="num1" step="any" required>
        <br><br>

        Enter Second Number:
        <input type="number" name="num2" step="any" required>
        <br><br>

        <button type="submit">Add</button>
    </form>

    <h3>Result: {result}</h3>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5051)
