from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        nama = request.form.get("nama")
        nim = request.form.get("nim")
        jk = request.form.get("jk")

        data = {
            "nama": nama,
            "nim": nim,
            "jk": jk
        }

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
