import os
from datetime import datetime
from functools import wraps
from flask import (
    Flask, render_template, request, redirect, 
    url_for, flash, session
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import mysql.connector
from predictor import predict_eeg_file

# ==============================================================================
# BrainCare AI - Flask Application
# An Intelligent EEG-Based Clinical Decision Support System for Epileptic Seizure Detection
# ==============================================================================

app = Flask(__name__)
app.secret_key = 'braincare_ai_mca_secret_key'

# MySQL Database Configuration (XAMPP default)
DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3307,
    'user': 'root',
    'password': '',
    'database': 'seizureDB'
}

# Upload directory configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'edf'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Database helper function
def get_db():
    return mysql.connector.connect(**DB_CONFIG)


def query_db(query, args=(), one=False, commit=False):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, args)
    
    if commit:
        conn.commit()
        last_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return last_id
        
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return (result[0] if result else None) if one else result


# Login verification decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'doctor_id' not in session:
            flash('Please login to access the system.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ==============================================================================
# AUTHENTICATION MODULE (DOCTOR LOGIN)
# ==============================================================================

@app.route('/')
def index():
    if 'doctor_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        doctor = query_db(
            "SELECT * FROM Doctors WHERE Username = %s", 
            (username,), one=True
        )
        
        if doctor:
            # Check hashed password or direct match
            valid = False
            try:
                valid = check_password_hash(doctor['Password'], password)
            except Exception:
                pass
            if not valid and doctor['Password'] == password:
                valid = True
                
            if valid:
                session['doctor_id'] = doctor['DoctorID']
                session['doctor_name'] = doctor['DoctorName']
                session['username'] = doctor['Username']
                flash(f"Welcome, Dr. {doctor['DoctorName']}", "success")
                return redirect(url_for('dashboard'))
                
        flash("Invalid username or password.", "danger")
        
    return render_template('login.html')


@app.route('/register')
def register():
    flash("Doctor registration is restricted. Accounts are provisioned directly by Hospital Administration.", "warning")
    return redirect(url_for('login'))


@app.route('/logout')
def logout():
    session.clear()
    flash("You have logged out successfully.", "info")
    return redirect(url_for('login'))


# ==============================================================================
# DASHBOARD MODULE
# ==============================================================================

@app.route('/dashboard')
@login_required
def dashboard():
    doctor_id = session['doctor_id']
    
    # Total registered patients under this doctor
    patient_count = query_db(
        "SELECT COUNT(*) as count FROM Patients WHERE DoctorID = %s",
        (doctor_id,), one=True
    )['count']
    
    # Total EEG Analyses from database
    total_analyses = query_db(
        """SELECT COUNT(*) as count FROM EEG_Analysis a 
           JOIN Patients p ON a.PatientID = p.PatientID 
           WHERE p.DoctorID = %s""",
        (doctor_id,), one=True
    )['count']
    
    # Seizure cases identified
    seizure_count = query_db(
        """SELECT COUNT(*) as count FROM EEG_Analysis a 
           JOIN Patients p ON a.PatientID = p.PatientID 
           WHERE p.DoctorID = %s AND a.Prediction = 'Seizure'""",
        (doctor_id,), one=True
    )['count']
    
    # Non-seizure / normal cases
    normal_count = query_db(
        """SELECT COUNT(*) as count FROM EEG_Analysis a 
           JOIN Patients p ON a.PatientID = p.PatientID 
           WHERE p.DoctorID = %s AND a.Prediction = 'Non-Seizure'""",
        (doctor_id,), one=True
    )['count']
    
    # Recent Patients Table (Hospital view)
    recent_patients = query_db(
        """SELECT * FROM Patients 
           WHERE DoctorID = %s 
           ORDER BY CreatedAt DESC LIMIT 5""",
        (doctor_id,)
    )
    
    return render_template(
        'dashboard.html',
        patient_count=patient_count,
        total_analyses=total_analyses,
        seizure_count=seizure_count,
        normal_count=normal_count,
        recent_patients=recent_patients
    )


# ==============================================================================
# PATIENT MANAGEMENT MODULE (ADD, VIEW, EDIT, SEARCH)
# ==============================================================================

@app.route('/patients')
@login_required
def patients():
    doctor_id = session['doctor_id']
    search_query = request.args.get('search', '').strip()
    
    if search_query:
        # Search by name, phone, or email
        sql = """SELECT * FROM Patients 
                 WHERE DoctorID = %s AND (PatientName LIKE %s OR Phone LIKE %s OR Email LIKE %s)
                 ORDER BY CreatedAt DESC"""
        pattern = f"%{search_query}%"
        patient_list = query_db(sql, (doctor_id, pattern, pattern, pattern))
    else:
        patient_list = query_db(
            "SELECT * FROM Patients WHERE DoctorID = %s ORDER BY CreatedAt DESC",
            (doctor_id,)
        )
        
    return render_template('patients.html', patients=patient_list, search=search_query)


@app.route('/patients/add', methods=['GET', 'POST'])
@login_required
def add_patient():
    if request.method == 'POST':
        name = request.form.get('patient_name', '').strip()
        age = request.form.get('age', '').strip()
        gender = request.form.get('gender', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        history = request.form.get('medical_history', '').strip()
        
        if not name or not age or not gender:
            flash("Patient Name, Age, and Gender are required.", "warning")
            return redirect(url_for('add_patient'))
            
        query_db(
            """INSERT INTO Patients 
               (DoctorID, PatientName, Age, Gender, Phone, Email, MedicalHistory) 
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (session['doctor_id'], name, age, gender, phone, email, history),
            commit=True
        )
        flash(f"Patient {name} has been added successfully.", "success")
        return redirect(url_for('patients'))
        
    return render_template('add_patient.html')


@app.route('/patients/edit/<int:patient_id>', methods=['GET', 'POST'])
@login_required
def edit_patient(patient_id):
    patient = query_db(
        "SELECT * FROM Patients WHERE PatientID = %s AND DoctorID = %s",
        (patient_id, session['doctor_id']), one=True
    )
    if not patient:
        flash("Patient record not found.", "danger")
        return redirect(url_for('patients'))
        
    if request.method == 'POST':
        name = request.form.get('patient_name', '').strip()
        age = request.form.get('age', '').strip()
        gender = request.form.get('gender', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        history = request.form.get('medical_history', '').strip()
        
        query_db(
            """UPDATE Patients 
               SET PatientName = %s, Age = %s, Gender = %s, Phone = %s, Email = %s, MedicalHistory = %s 
               WHERE PatientID = %s AND DoctorID = %s""",
            (name, age, gender, phone, email, history, patient_id, session['doctor_id']),
            commit=True
        )
        flash(f"Patient {name} updated successfully.", "success")
        return redirect(url_for('patients'))
        
    return render_template('edit_patient.html', patient=patient)


@app.route('/delete-patient/<int:patient_id>', methods=['POST'])
@login_required
def delete_patient(patient_id):
    doctor_id = session['doctor_id']
    patient = query_db(
        "SELECT PatientName FROM Patients WHERE PatientID = %s AND DoctorID = %s",
        (patient_id, doctor_id), one=True
    )
    if not patient:
        flash("Patient record not found or access denied.", "danger")
        return redirect(url_for('patients'))
        
    # Cascade delete associated EEG analysis records first
    query_db(
        "DELETE FROM EEG_Analysis WHERE PatientID = %s",
        (patient_id,), commit=True
    )
    query_db(
        "DELETE FROM Patients WHERE PatientID = %s AND DoctorID = %s",
        (patient_id, doctor_id), commit=True
    )
    flash(f"Patient #{patient_id} ({patient['PatientName']}) and all associated records deleted successfully.", "info")
    return redirect(url_for('patients'))


# ==============================================================================
# EEG UPLOAD & ANALYSIS MODULE
# ==============================================================================

@app.route('/upload-eeg', methods=['GET', 'POST'])
@login_required
def upload_eeg():
    doctor_id = session['doctor_id']
    patient_list = query_db(
        "SELECT PatientID, PatientName, Age, Gender FROM Patients WHERE DoctorID = %s ORDER BY PatientName",
        (doctor_id,)
    )
    
    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        if not patient_id:
            flash("Please select a patient.", "warning")
            return redirect(url_for('upload_eeg'))
            
        if 'eeg_file' not in request.files:
            flash("No file was selected for upload.", "warning")
            return redirect(url_for('upload_eeg'))
            
        file = request.files['eeg_file']
        if file.filename == '':
            flash("Please select a valid file.", "warning")
            return redirect(url_for('upload_eeg'))
            
        if not allowed_file(file.filename):
            flash("Invalid file format. Please upload a clinical European Data Format (.edf) recording.", "danger")
            return redirect(url_for('upload_eeg'))
            
        # Validate and save file securely
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_")
        saved_name = timestamp + filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], saved_name)
        file.save(file_path)
        
        # Run live XGBoost inference on the uploaded EEG file
        try:
            results = predict_eeg_file(file_path)
            
            # Save analysis results to MySQL database
            analysis_id = query_db(
                """INSERT INTO EEG_Analysis 
                   (PatientID, FileName, Prediction, ConfidenceScore, AnalysisDate) 
                   VALUES (%s, %s, %s, %s, %s)""",
                (
                    patient_id, filename, results['prediction'], 
                    results['confidence'], datetime.now()
                ),
                commit=True
            )
            
            flash("EEG signal processed and analyzed successfully by XGBoost!", "success")
            return redirect(url_for('result', analysis_id=analysis_id))
            
        except Exception as e:
            flash(f"Error analyzing EEG recording: {str(e)}", "danger")
            return redirect(url_for('upload_eeg'))
        
    return render_template(
        'upload_eeg.html', 
        patients=patient_list
    )


# ==============================================================================
# ANALYSIS RESULTS, CLINICAL REPORTS & HISTORY MODULES
# ==============================================================================

@app.route('/result/<int:analysis_id>')
@login_required
def result(analysis_id):
    doctor_id = session['doctor_id']
    analysis = query_db(
        """SELECT a.*, p.PatientName, p.Age, p.Gender, p.MedicalHistory, d.DoctorName
           FROM EEG_Analysis a
           JOIN Patients p ON a.PatientID = p.PatientID
           JOIN Doctors d ON p.DoctorID = d.DoctorID
           WHERE a.AnalysisID = %s AND d.DoctorID = %s""",
        (analysis_id, doctor_id), one=True
    )
    if not analysis:
        flash("Analysis record not found.", "danger")
        return redirect(url_for('dashboard'))
        
    return render_template('result.html', analysis=analysis)


@app.route('/history')
@login_required
def history():
    doctor_id = session['doctor_id']
    patient_id = request.args.get('patient_id')
    search = request.args.get('search', '').strip()
    status_filter = request.args.get('filter', '').strip()
    
    query = """SELECT a.*, p.PatientName 
               FROM EEG_Analysis a 
               JOIN Patients p ON a.PatientID = p.PatientID 
               WHERE p.DoctorID = %s"""
    params = [doctor_id]
    
    if patient_id:
        query += " AND a.PatientID = %s"
        params.append(patient_id)
        
    if search:
        query += " AND (p.PatientName LIKE %s OR a.FileName LIKE %s)"
        params.extend([f"%{search}%", f"%{search}%"])
        
    if status_filter in ['Seizure', 'Non-Seizure']:
        query += " AND a.Prediction = %s"
        params.append(status_filter)
        
    query += " ORDER BY a.AnalysisDate DESC"
    
    analyses = query_db(query, tuple(params))
    return render_template('history.html', analyses=analyses, search=search, status_filter=status_filter, patient_id=patient_id)


@app.route('/report/<int:analysis_id>')
@login_required
def report(analysis_id):
    doctor_id = session['doctor_id']
    analysis = query_db(
        """SELECT a.*, p.PatientName, p.Age, p.Gender, p.Phone, p.Email, p.MedicalHistory, d.DoctorName, d.Email as DoctorEmail
           FROM EEG_Analysis a
           JOIN Patients p ON a.PatientID = p.PatientID
           JOIN Doctors d ON p.DoctorID = d.DoctorID
           WHERE a.AnalysisID = %s AND d.DoctorID = %s""",
        (analysis_id, doctor_id), one=True
    )
    if not analysis:
        flash("Report not found.", "danger")
        return redirect(url_for('dashboard'))
        
    return render_template('report.html', analysis=analysis, now=datetime.now())


# ==============================================================================
# MAIN ENTRY POINT
# ==============================================================================
if __name__ == '__main__':
    print("\n========================================================")
    print(" BrainCare AI - Clinical Decision Support System")
    print(" Running at: http://127.0.0.1:5000")
    print("========================================================\n")
    app.run(debug=True, use_reloader=False, port=5000)
