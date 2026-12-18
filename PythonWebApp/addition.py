from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def addition():

    result = ""
    error = ""

    if request.method == "POST":

        try:
            num1 = float(request.form["num1"])
            num2 = float(request.form["num2"])

            if num1 < 0 or num2 < 0:
                error = "Error: Negative numbers are not allowed."
            else:
                result = num1 + num2

        except ValueError:
            error = "Error: Please enter valid numbers."

    return f"""
    <h2>Python Addition Calculator-Updated Verrsion1</h2>

    <form method="POST">

        Enter First Number:
        <input type="number" name="num1"
               step="any" required>
        <br><br>

        Enter Second Number:
        <input type="number" name="num2"
               step="any" required>
        <br><br>

        <button type="submit">Add</button>

    </form>

    <h3>{error}</h3>

    <h3>Result: {result}</h3>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5051)
