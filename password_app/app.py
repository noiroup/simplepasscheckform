from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

CORRECT_PASSWORD = "python123"

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        entered_password = request.form.get("password", "")
        if entered_password.lower() == CORRECT_PASSWORD:
            return redirect(url_for("success"))
        else:
            message = "❌ Wrong password"
    return render_template("login.html", message=message)

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
