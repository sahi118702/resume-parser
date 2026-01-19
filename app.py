from flask import Flask, render_template, request
from extractor import extract_resume

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    data = None
    if request.method == 'POST':
        file = request.files['resume']
        if file:
            data = extract_resume(file)
    return render_template('index.html', data=data)

if __name__ == "__main__":
    app.run(debug=True)