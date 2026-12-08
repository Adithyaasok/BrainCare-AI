import os

# Database configuration for XAMPP MySQL
DB_CONFIG = {
    'host': '127.0.0.1',
    'port': 3307,
    'user': 'root',
    'password': '',          # Default XAMPP has no password
    'database': 'seizureDB'
}

# Secret key for Flask session management
SECRET_KEY = 'eeg_seizure_detection_secret_key'

# Folder where doctors' uploaded EEG files will be stored
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
ALLOWED_EXTENSIONS = {'edf'}

# Ensure the upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
