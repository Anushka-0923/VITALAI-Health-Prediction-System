from flask import Flask, render_template, request, redirect
import sqlite3
import google.generativeai as genai

from dotenv import load_dotenv
import os

# Flask App Setup
app = Flask(__name__)
load_dotenv()

# Gemini AI Configuration
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)
model = genai.GenerativeModel("gemini-2.0-flash")

# Home Page Route
@app.route('/')
def home():
    return render_template("home.html")


# Patient Form Page
@app.route('/form')
def form():
    return render_template("index.html")

# Add Patient and Generate AI Remarks
@app.route('/add', methods=['POST'])
def add_patient():

    fullname = request.form['fullname']
    dob = request.form['dob']
    email = request.form['email']
    import re

    if not re.match(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$', email):
        return render_template(
            "index.html",
            error="Please enter a valid email address."
    )
    glucose = request.form['glucose']
    haemoglobin = request.form['haemoglobin']
    cholesterol = request.form['cholesterol']

    glucose = float(glucose)
    haemoglobin = float(haemoglobin)
    cholesterol = float(cholesterol)

    prompt = f"""
    Patient Blood Report:

    Glucose: {glucose} mg/dL
    Haemoglobin: {haemoglobin} g/dL
    Cholesterol: {cholesterol} mg/dL

    'Low/Moderate/High risk estimate based on glucose ___ mg/dL, haemoglobin ___ g/dL, and cholesterol ___ mg/dL. Possible concern: ___.'
    Keep the remark short, professional, and do not add diagnosis disclaimer.
    """
    
    # AI Health Prediction Logic
    try:
        response = model.generate_content(prompt)
        remarks = response.text
         
        if glucose >= 100 and "Low" in remarks:
                remarks = remarks.replace("Low", "Moderate")

        if glucose > 140 or cholesterol > 240:
            if "High" not in remarks:
                remarks = remarks.replace("Low", "High")
                remarks = remarks.replace("Moderate", "High")

    except:
        
        if glucose > 140 or cholesterol > 200:
            remarks =  (
                f"High risk estimate based on glucose {glucose:.1f} mg/dL, "
                f"haemoglobin {haemoglobin:.1f} g/dL, and "
                f"cholesterol {cholesterol:.1f} mg/dL. "
                f"Possible concern: elevated glucose or cholesterol levels."
            )
        
        elif haemoglobin < 10:
            remarks =(
                f"Moderate risk estimate based on glucose {glucose:.1f} mg/dL, "
                f"haemoglobin {haemoglobin:.1f} g/dL, and "
                f"cholesterol {cholesterol:.1f} mg/dL. "
                f"Possible concern: low haemoglobin level."
            )
            
        else:
            remarks = (
                f"Low risk estimate based on glucose {glucose:.1f} mg/dL, "
                f"haemoglobin {haemoglobin:.1f} g/dL, and "
                f"cholesterol {cholesterol:.1f} mg/dL. "
                f"No major abnormalities detected."
            )

    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE email = ?",
        (email,)
    )

    existing_patient = cursor.fetchone()

    if existing_patient:
        conn.close()
        return """
        <script>
            alert('Patient already exists!');
            window.location.href='/form';
        </script>
        """

    cursor.execute("""
    INSERT INTO patients
    (fullname,dob,email,glucose,haemoglobin,cholesterol,remarks)
    VALUES (?,?,?,?,?,?,?)
    """, (
        fullname,
        dob,
        email,
        glucose,
        haemoglobin,
        cholesterol,
        remarks
    ))

    conn.commit()
    conn.close()

    return redirect('/patients')

# View Patient Records
@app.route('/patients')
def view_patients():
    

    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")

    rows = cursor.fetchall()

    conn.close()

    return render_template("patients.html", patients=rows)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@app.route('/edit/<int:id>', methods=['GET', 'POST'])

# Edit Patient Record
def edit_patient(id):

    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    if request.method == 'POST':

        fullname = request.form['fullname']
        dob = request.form['dob']
        email = request.form['email']
        glucose = request.form['glucose']
        haemoglobin = request.form['haemoglobin']
        cholesterol = request.form['cholesterol']

        glucose = float(glucose)
        haemoglobin = float(haemoglobin)
        cholesterol = float(cholesterol)

        prompt = f"""
        Patient Blood Report:

        Glucose: {glucose}
        Haemoglobin: {haemoglobin}
        Cholesterol: {cholesterol}

        Based on these blood values,
        predict a possible health condition
        or risk in ONE short sentence.
        Do not give medical diagnosis disclaimer.
        """

        try:
            response = model.generate_content(prompt)
            remarks = response.text

            # Rule correction
            if glucose >= 100 and "Low" in remarks:
                remarks = remarks.replace("Low", "Moderate")

            if glucose > 140 or cholesterol > 240:
                if "High" not in remarks:
                    remarks = remarks.replace("Low", "High")
                    remarks = remarks.replace("Moderate", "High")

        except:
            if glucose > 140 or cholesterol > 240:

                remarks = (
                    f"High risk estimate based on glucose {glucose:.1f} mg/dL, "
                    f"haemoglobin {haemoglobin:.1f} g/dL, and "
                    f"cholesterol {cholesterol:.1f} mg/dL. "
                    f"Possible concern: elevated glucose or cholesterol levels."
                )

            elif haemoglobin < 10:

                remarks = (
                    f"Moderate risk estimate based on glucose {glucose:.1f} mg/dL, "
                    f"haemoglobin {haemoglobin:.1f} g/dL, and "
                    f"cholesterol {cholesterol:.1f} mg/dL. "
                    f"Possible concern: low haemoglobin level."
                )

            else:

                remarks = (
                    f"Low risk estimate based on glucose {glucose:.1f} mg/dL, "
                    f"haemoglobin {haemoglobin:.1f} g/dL, and "
                    f"cholesterol {cholesterol:.1f} mg/dL. "
                    f"No major abnormalities detected."
                )

        cursor.execute("""
        UPDATE patients
        SET fullname=?, dob=?, email=?, glucose=?, haemoglobin=?, cholesterol=?, remarks=?
        WHERE id=?
        """, (
            fullname,
            dob,
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks,
            id
        ))

        conn.commit()
        conn.close()

        return redirect('/patients')

    cursor.execute("SELECT * FROM patients WHERE id=?", (id,))
    patient = cursor.fetchone()

    conn.close()

    return render_template("edit.html", patient=patient)

@app.route('/delete/<int:id>')

# Delete Patient Record
def delete_patient(id):

    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM patients WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/patients')

if __name__ == "__main__":
    app.run(debug=True)