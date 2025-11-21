"""
Database models for the Health AI Dashboard
"""

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json
from app import db

class User(UserMixin, db.Model):
    """User model with role-based access"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(120))
    last_name = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    
    # Role: 'patient', 'healthcare_worker', 'leader', 'admin'
    role = db.Column(db.String(50), default='patient', nullable=False)
    
    # Language preference: 'en', 'ar', 'hi', 'ur'
    language = db.Column(db.String(10), default='en')
    
    # 2FA settings
    two_fa_enabled = db.Column(db.Boolean, default=False)
    two_fa_secret = db.Column(db.String(255))
    
    # Profile info
    age = db.Column(db.Integer)
    gender = db.Column(db.String(20))  # 'male', 'female', 'other'
    region = db.Column(db.String(120))  # Kuwait region/city
    
    # Account status
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    health_records = db.relationship('HealthRecord', backref='user', lazy=True, cascade='all, delete-orphan')
    predictions = db.relationship('Prediction', backref='user', lazy=True, cascade='all, delete-orphan')
    uploads = db.relationship('DataUpload', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'role': self.role,
            'language': self.language,
            'age': self.age,
            'gender': self.gender,
            'region': self.region,
            'created_at': self.created_at.isoformat()
        }


class HealthRecord(db.Model):
    """Personal health records for patients"""
    __tablename__ = 'health_records'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    # Vital signs
    age = db.Column(db.Integer)
    weight = db.Column(db.Float)  # kg
    height = db.Column(db.Float)  # cm
    blood_pressure_systolic = db.Column(db.Integer)  # mmHg
    blood_pressure_diastolic = db.Column(db.Integer)  # mmHg
    blood_sugar = db.Column(db.Float)  # mg/dL
    cholesterol = db.Column(db.Float)  # mg/dL
    heart_rate = db.Column(db.Integer)  # bpm
    
    # Lifestyle
    smoking = db.Column(db.Boolean, default=False)
    alcohol = db.Column(db.Boolean, default=False)
    exercise_hours_per_week = db.Column(db.Float, default=0)
    diet_type = db.Column(db.String(50))  # 'balanced', 'high_fat', 'high_sugar', etc.
    
    # Medical history
    family_history = db.Column(db.JSON)  # {'diabetes': True, 'heart_disease': False, ...}
    chronic_conditions = db.Column(db.JSON)  # List of conditions
    medications = db.Column(db.JSON)  # List of current medications
    
    # Metadata
    gender = db.Column(db.String(20))
    region = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    predictions = db.relationship('Prediction', backref='health_record', lazy=True, cascade='all, delete-orphan')
    
    def calculate_bmi(self):
        """Calculate BMI from weight and height"""
        if self.weight and self.height:
            height_m = self.height / 100
            return round(self.weight / (height_m ** 2), 2)
        return None
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'age': self.age,
            'weight': self.weight,
            'height': self.height,
            'bmi': self.calculate_bmi(),
            'blood_pressure': f"{self.blood_pressure_systolic}/{self.blood_pressure_diastolic}",
            'blood_sugar': self.blood_sugar,
            'cholesterol': self.cholesterol,
            'heart_rate': self.heart_rate,
            'smoking': self.smoking,
            'alcohol': self.alcohol,
            'exercise_hours_per_week': self.exercise_hours_per_week,
            'diet_type': self.diet_type,
            'gender': self.gender,
            'region': self.region,
            'created_at': self.created_at.isoformat()
        }


class Prediction(db.Model):
    """AI predictions for diseases"""
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    health_record_id = db.Column(db.Integer, db.ForeignKey('health_records.id'), nullable=True)
    
    # Disease predictions (JSON format: {'disease_name': probability, ...})
    predictions = db.Column(db.JSON, nullable=False)
    
    # Top risk disease
    top_disease = db.Column(db.String(120))
    top_disease_probability = db.Column(db.Float)
    
    # Risk explanation (simplified SHAP-like explanation)
    risk_explanation = db.Column(db.JSON)  # {'feature': 'value', 'impact': 'positive/negative', ...}
    
    # Recommendations
    recommendations = db.Column(db.JSON)  # List of prevention tips and lifestyle changes
    
    # Model info
    model_version = db.Column(db.String(50), default='1.0')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'predictions': self.predictions,
            'top_disease': self.top_disease,
            'top_disease_probability': self.top_disease_probability,
            'risk_explanation': self.risk_explanation,
            'recommendations': self.recommendations,
            'model_version': self.model_version,
            'created_at': self.created_at.isoformat()
        }


class DataUpload(db.Model):
    """Track CSV/data uploads from users"""
    __tablename__ = 'data_uploads'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500))
    file_size = db.Column(db.Integer)  # bytes
    
    # Upload metadata
    rows_count = db.Column(db.Integer)
    columns = db.Column(db.JSON)  # List of column names
    
    # Processing status
    status = db.Column(db.String(50), default='pending')  # 'pending', 'processing', 'completed', 'failed'
    error_message = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    processed_at = db.Column(db.DateTime)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'filename': self.filename,
            'rows_count': self.rows_count,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


class Hospital(db.Model):
    """Hospital information for the map"""
    __tablename__ = 'hospitals'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    city = db.Column(db.String(120), nullable=False)
    region = db.Column(db.String(120))
    
    # Location
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    
    # Details
    hospital_type = db.Column(db.String(50))  # 'general', 'specialized', 'clinic'
    services = db.Column(db.JSON)  # List of services: ['cardiology', 'pediatrics', ...]
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    website = db.Column(db.String(255))
    
    # Hours
    opening_hours = db.Column(db.String(50))  # e.g., "24/7" or "8:00-20:00"
    
    # Capacity
    bed_count = db.Column(db.Integer)
    emergency_room = db.Column(db.Boolean, default=False)
    
    # Additional info
    year_established = db.Column(db.Integer)
    description = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'city': self.city,
            'region': self.region,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'hospital_type': self.hospital_type,
            'services': self.services,
            'phone': self.phone,
            'email': self.email,
            'website': self.website,
            'opening_hours': self.opening_hours,
            'bed_count': self.bed_count,
            'emergency_room': self.emergency_room,
            'year_established': self.year_established
        }


class DiseaseHotspot(db.Model):
    """Disease hotspot data for the map"""
    __tablename__ = 'disease_hotspots'
    
    id = db.Column(db.Integer, primary_key=True)
    disease_name = db.Column(db.String(120), nullable=False)
    region = db.Column(db.String(120), nullable=False)
    city = db.Column(db.String(120))
    
    # Location (centroid of the region)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    
    # Statistics
    case_count = db.Column(db.Integer)
    prevalence_rate = db.Column(db.Float)  # percentage
    trend = db.Column(db.String(50))  # 'increasing', 'stable', 'decreasing'
    
    # Forecasting
    forecast_2026 = db.Column(db.Float)
    forecast_2027 = db.Column(db.Float)
    forecast_2028 = db.Column(db.Float)
    forecast_2029 = db.Column(db.Float)
    forecast_2030 = db.Column(db.Float)
    
    # Metadata
    year = db.Column(db.Integer, default=2024)
    data_source = db.Column(db.String(255))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'disease_name': self.disease_name,
            'region': self.region,
            'city': self.city,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'case_count': self.case_count,
            'prevalence_rate': self.prevalence_rate,
            'trend': self.trend,
            'year': self.year
        }


class HealthAlert(db.Model):
    """Real-time health alerts and notifications"""
    __tablename__ = 'health_alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    alert_type = db.Column(db.String(50))  # 'outbreak', 'warning', 'info'
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    region = db.Column(db.String(120))
    disease = db.Column(db.String(120))
    
    # Alert status
    is_active = db.Column(db.Boolean, default=True)
    severity = db.Column(db.String(50))  # 'low', 'medium', 'high', 'critical'
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    expires_at = db.Column(db.DateTime)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'alert_type': self.alert_type,
            'title': self.title,
            'description': self.description,
            'region': self.region,
            'disease': self.disease,
            'severity': self.severity,
            'created_at': self.created_at.isoformat()
        }
