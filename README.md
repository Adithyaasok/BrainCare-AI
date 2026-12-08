# BrainCare AI — EEG Seizure Detection System

> An AI-powered clinical decision support web application that analyzes multi-channel `.edf` EEG recordings using **XGBoost** to detect epileptic seizures, manage patient records, and generate diagnostic reports for medical professionals.

<div align="center">
  <img src="./report_images/screenshot_upload.png" width="48%" alt="EEG Upload Screen" />
  <img src="./report_images/screenshot_clinical_report.png" width="48%" alt="Clinical Diagnostic Report" />
</div>

---

## Key Features

- **Automated `.edf` EEG Inference:** Processes raw European Data Format (`.edf`) recordings using `MNE`, applies a `0.5–40.0 Hz` FIR bandpass filter, and evaluates overlapping sliding windows.
- **Time & Frequency Domain Feature Extraction:** Computes `187` engineered features across `18` standard bipolar channels (`FP1-F7` to `CZ-PZ`) using `4s` windows (`50%` overlap at `256 Hz`), combining statistical metrics (`mean`, `std`, `variance`, `skewness`, `kurtosis`, `line length`) with Welch's Power Spectral Density across `delta`, `theta`, `alpha`, `beta`, and `gamma` bands.
- **Calibrated Seizure Classification:** Uses a trained `XGBoost` classifier (`seizure_xgboost_model.json`) + `StandardScaler` (`scaler.joblib`) with a calibrated patient-level threshold (`0.760`) to detect seizure epochs and pinpoint exact seizure timestamp intervals (`MM:SS`).
- **Clinical Management Portal:** Doctor authentication, patient CRUD workflows, historical EEG analysis logs, and printable diagnostic reports backed by **MySQL** and **Bootstrap 5**.

---

## System Architecture

<div align="center">
  <img src="./report_images/system_architecture.png" width="88%" alt="BrainCare AI System Architecture" />
</div>

### Signal Processing & Model Performance

<div align="center">
  <img src="./report_images/eeg_psd_waveform.png" width="48%" alt="EEG Waveform and Welch PSD" />
  <img src="./report_images/cm_roc_curve.png" width="48%" alt="Confusion Matrix and ROC Curve" />
</div>

---

## Tech Stack

- **Backend:** Python, Flask, Werkzeug
- **Machine Learning & Signal Processing:** XGBoost, scikit-learn, MNE, SciPy, NumPy, pandas, joblib
- **Database:** MySQL (`database.sql`)
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5

---

## Project Structure

```text
BrainCare-AI/
├── app.py                              # Flask web application & routes
├── predictor.py                        # EEG signal preprocessing & XGBoost inference
├── config.py                           # Local MySQL & upload configuration
├── database.sql                        # MySQL schema (Doctors, Patients, EEG_Analysis)
├── requirements.txt                    # Python dependencies
├── seizure_xgboost_model.json          # Trained XGBoost model
├── scaler.joblib                       # Fitted feature scaler
├── DATAPREPARATION.ipynb               # CHB-MIT EEG preprocessing notebook
├── model_training.ipynb                # XGBoost training & evaluation notebook
├── templates/                          # Jinja2 HTML views
├── static/                             # Custom CSS assets
├── report_images/                      # Architecture, ER, model plots & UI screenshots
├── PROJECT_REPORT_BRAINCARE_AI.md      # Full project report (Markdown)
├── BrainCare_AI_Mini_Project_Report.docx
└── seizureprojectppt2.pptx
```

---

## Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Adithyaasok/BrainCare-AI.git
   cd BrainCare-AI
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up MySQL (`database.sql`)**
   - Start MySQL (e.g., via XAMPP on port `3307`, or update `DB_CONFIG` in `app.py` / `config.py` to match your MySQL port/credentials).
   - Import `database.sql` to create `seizureDB` and the default demo account:
     - **Username:** `doctor`
     - **Password:** `password123`

4. **Run the application**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser and upload any `.edf` EEG recording (for example, recordings from the CHB-MIT Scalp EEG Database).

---

## Documentation

- [Project Report (Markdown)](./PROJECT_REPORT_BRAINCARE_AI.md)
- [Mini Project Report (.docx)](./BrainCare_AI_Mini_Project_Report.docx)
- [Presentation Slides (.pptx)](./seizureprojectppt2.pptx)
- [ER Diagram](./report_images/er_diagram.png) · [Use Case Diagram](./report_images/use_case_diagram.png)
