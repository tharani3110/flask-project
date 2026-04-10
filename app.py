from flask import Flask, request, Response
from flask_cors import CORS
import csv
import io

app = Flask(__name__)
CORS(app)

def get_level(exp):
    if exp < 2:
        return "Beginner"
    elif exp <= 5:
        return "Intermediate"
    else:
        return "Expert"

@app.route('/profile', methods=['POST'])
def profile():
    data = request.get_json()

    name = data.get('name')
    age = data.get('age')
    experience = data.get('experience')
    qualification = data.get('qualification')
    expertise = data.get('expertise', [])

    # Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)

    # Header row
    writer.writerow(["Name", "Age", "Experience", "Qualification", "Expertise", "Level"])

    # Data row
    writer.writerow([
        name,
        age,
        f"{experience} years",
        qualification,
        ", ".join(expertise),
        get_level(experience)
    ])

    # Prepare response for download
    response = Response(output.getvalue(), mimetype="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=profile.csv"

    return response

if __name__ == '__main__':
    app.run(debug=True)