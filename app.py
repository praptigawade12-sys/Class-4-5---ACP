from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/resume', methods=['POST'])
def resume():
    details = {
        "name": request.form['name'],
        "age": request.form['age'],
        "email": request.form['email'],
        "phone": request.form['phone'],
        "address": request.form['address'],
        "linkedin": request.form['linkedin'],
        "github": request.form['github'],
        "summary": request.form['summary'],
        "education": request.form['education'],
        "skills": request.form['skills'],
        "projects": request.form['projects'],
        "experience": request.form['experience']
    }

    return render_template("resume.html", **details)

if __name__ == "__main__":
    app.run(debug=True)
