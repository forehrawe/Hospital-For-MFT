from flask import Flask, request, render_template
from model import db, Nurse, Doctor, Visit, Ward, Patient
from datetime import datetime

app = Flask(__name__)

db.connect()
db.execute_sql('PRAGMA foreign_keys = ON;')
db.create_tables([Nurse, Doctor, Visit, Ward, Patient])



@app.route('/')
def home():
    return render_template('home.html')

# -------------------- Patients -----------------------------------------------
@app.route('/patients', methods=['POST', 'GET'])
def patients():
    return render_template('patients/patients.html')

@app.route('/patients/add', methods=['POST', 'GET'])
def addpatients():
    db.execute_sql('PRAGMA foreign_keys = ON;')
    message = None
    if request.method == "POST":
        name = request.form.get('name')
        family = request.form.get('family')
        ncode = request.form.get('ncode')
        problem = request.form.get('problem')
        try:
            Patient.create(
                name=name,
                family=family,
                nationalCode=ncode,
                problem=problem,
                dateRegistered=int(datetime.now().timestamp())
            )
            message = 'Successfully Added'
        except:
            message = 'Error'
    return render_template('patients/add_patients.html', message=message)

@app.route('/patients/del', methods=['GET', 'POST'])
def delete_patient():
    message = None
    if request.method == "POST":
        try:
            patient_id = int(request.form.get('id'))
            patient = Patient.get(Patient.id == patient_id)
            patient.delete_instance()
            message = "Deleted successfully"
        except Exception as e:
            message = f"Error: {e}"
    
    return render_template('patients/delete_patients.html', message=message)


@app.route('/patients/read', methods=['GET', 'POST'])
def showpatients():
    result = Patient.select()
    return render_template('patients/show_patients.html', result=result)


# -------------------- Nurses ---------------------------------------------------------------------------------------
@app.route('/nurses', methods=['POST', 'GET'])
def nurses():
    return render_template('nurses/nurses.html')

@app.route('/nurses/add', methods=['POST', 'GET'])
def addnurses():
    db.execute_sql('PRAGMA foreign_keys = ON;')
    message = None
    if request.method == "POST":
        name = request.form.get('name')
        family = request.form.get('family')
        ncode = request.form.get('ncode')
        ward = request.form.get('ward')
        try:
            Nurse.create(
                name=name,
                family=family,
                nationalCode=ncode,
                ward=ward
            )
            message = 'Successfully Added'
        except:
            message = 'Error'
    return render_template('nurses/add_nurses.html', message=message)

@app.route('/nurses/del', methods=['POST'])
def delete_nurse():
    nurse_id = request.form.get('id')
    nurse = Nurse.get(Nurse.id == nurse_id)
    if nurse:
        nurse.delete_instance()
        message = "deleted successfully"
    else:
        message = "Not Found"
    return render_template('nurses/delete_nurse.html', message=message)

@app.route('/nurses/read', methods=['GET', 'POST'])
def shownurses():
    result = Nurse.select()
    return render_template('nurses/show_nurses.html', result=result)


# -------------------- Doctors -------------------------------------------------
@app.route('/doctors', methods=['POST', 'GET'])
def doctors():
    return render_template('doctors/doctors.html')

@app.route('/doctors/add', methods=['POST', 'GET'])
def adddoctors():
    db.execute_sql('PRAGMA foreign_keys = ON;')
    message = None
    if request.method == "POST":
        name = request.form.get('name')
        family = request.form.get('family')
        ncode = request.form.get('ncode')
        expertise = request.form.get('expertise')
        ward = request.form.get('ward')
        try:
            Doctor.create(
                name=name,
                family=family,
                nationalCode=ncode,
                expertise=expertise,
                ward=ward
            )
            message = 'Successfully Added'
        except:
            message = 'Error'
    return render_template('doctors/add_doctors.html', message=message)

@app.route('/doctors/del', methods=['POST'])
def delete_doctor():
    doctor_id = request.form.get('id')
    doctor = Doctor.get(Doctor.id == doctor_id)
    if doctor:
        doctor.delete_instance()
        message = "deleted successfully"
    else:
        message = "Not Found"
    return render_template('doctors/delete_doctor.html', message=message)

@app.route('/doctors/read', methods=['GET'])
def show_doctors():
    result = Doctor.select()
    return render_template('doctors/show_doctors.html', result=result)



# -------------------- Wards ----------------------------
@app.route('/wards', methods=['POST', 'GET'])
def wards():
    return render_template('wards/wards.html')

@app.route('/wards/add', methods=['POST', 'GET'])
def addwards():
    db.execute_sql('PRAGMA foreign_keys = ON;')
    message = None
    if request.method == "POST":
        ward_name = request.form.get('ward_name')
        try:
            Ward.create(ward_name=ward_name)
            message = 'Successfully Added'
        except:
            message = 'Error'
    return render_template('wards/add_wards.html', message=message)

@app.route('/wards/del', methods=['POST', 'GET'])
def delete_ward():
    message = None
    if request.method == 'POST':
        ward_id = request.form.get('id')
        try:
            ward = Ward.get(Ward.id == ward_id)
            ward.delete_instance()
            message = "Deleted successfully"
        except Exception as e:
            message = f"Error {e}"
    return render_template('wards/delete_ward.html', message=message)

@app.route('/wards/read', methods=['GET', 'POST'])
def showwards():
    result = Ward.select()
    return render_template('wards/show_wards.html', result=result)


# -------------------- Visits -----------------------------------------------
@app.route('/visits')
def visits():
    return render_template('visits/visits.html')

@app.route('/visits/add', methods=['POST', 'GET'])
def addvisits():
    db.execute_sql('PRAGMA foreign_keys = ON;')
    message = None
    if request.method == "POST":
        patient_id = request.form.get('patient_id')
        doctor_id = request.form.get('doctor_id')
        try:
            Visit.create(
                patient=patient_id,
                doctor=doctor_id,
                date=int(datetime.now().timestamp())
            )
            message = 'Successfully Added'
        except:
            message = 'Error'
    return render_template('visits/add_visits.html', message=message)


@app.route('/visits/del', methods=['POST', 'GET'])
def delete_visit():
    message = None
    if request.method == 'POST':
        visit_id = request.form.get('id')
        try:
            visit = Visit.get(Visit.id == visit_id)
            visit.delete_instance()
            message = "Deleted successfully"
        except Exception as e:
            message = f'Error {e}'
    else:
        message = "Method Not Allowed"
    return render_template('visits/delete_visit.html', message=message)



@app.route('/visits/read', methods=['GET', 'POST'])
def showvisits():
    result = Visit.select()
    return render_template('visits/show_visits.html', result=result)


if __name__ == '__main__':
    app.run(debug=True)
