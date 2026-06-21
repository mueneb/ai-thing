from flask import Flask, render_template, request, redirect
from ai_utils import generate_summary

app = Flask(__name__, template_folder='templates', static_folder='static')

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/dashboard", methods=['GET', 'POST'])
def dashboard():  
    notes = ''
    summary = ''
    if request.method=='POST':
        notes = request.form.get('notes','').strip()
        try:
            summary = generate_summary(notes)
        except Exception as e:
            summary = f"Error: {str(e)}"
    return render_template("dashboard.html", notes=notes, summary=summary)

app.run(debug=True)

