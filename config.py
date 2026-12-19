import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
IS_SERVERLESS = bool(os.environ.get("VERCEL") or os.environ.get("AWS_LAMBDA_FUNCTION_NAME"))
DATA_DIR = "/tmp/ransomfed" if IS_SERVERLESS else BASE_DIR


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "ransomfed-cicd-secret-key-2026-change-in-prod")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(DATA_DIR, 'ransomfed.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(DATA_DIR, "uploads")
    REPORTS_FOLDER = os.path.join(DATA_DIR, "reports")
    ML_MODELS_FOLDER = os.path.join(DATA_DIR, "ml_models") if IS_SERVERLESS else os.path.join(BASE_DIR, "ml_models")
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload size
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)
    ALLOWED_EXTENSIONS = {
        "txt", "log", "json", "xml", "yml", "yaml", "py", "js", "ts", "sh", "ps1",
        "bat", "exe", "dll", "bin", "zip", "tar", "gz", "pdf", "doc", "docx",
        "csv", "lock", "toml", "ini", "cfg", "enc", "locked", "crypt", "ransom"
    }
