from flask import Flask, render_template, request, redirect


app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/dashboard", methods=['GET', 'POST'])
def dashboard():  
    if request.method=='POST':
        notes = request.form.get('notes','').strip()
        print(notes)
    return render_template("dashboard.html", notes=notes)

app.run(debug=True)

