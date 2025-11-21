"""
Seed database with sample data
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from models import User, Hospital, DiseaseHotspot, HealthAlert
from datetime import datetime, timedelta

def seed_database():
    """Populate database with sample data"""
    app = create_app()
    
    with app.app_context():
        print("Initializing database...")
        
        # Drop and create all tables
        db.drop_all()
        db.create_all()
        
        print("✓ Database tables created")
        print("Creating sample users...")
        
        # Create admin user
        admin = User(
            username='admin',
            email='admin@healthdashboard.com',
            first_name='Admin',
            last_name='User',
            role='admin',
            language='en'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Create healthcare worker
        worker = User(
            username='worker1',
            email='worker@healthdashboard.com',
            first_name='Healthcare',
            last_name='Worker',
            role='healthcare_worker',
            language='en'
        )
        worker.set_password('worker123')
        db.session.add(worker)
        
        # Create leader
        leader = User(
            username='leader1',
            email='leader@healthdashboard.com',
            first_name='Health',
            last_name='Leader',
            role='leader',
            language='en'
        )
        leader.set_password('leader123')
        db.session.add(leader)
        
        # Create sample patients
        for i in range(5):
            patient = User(
                username=f'patient{i+1}',
                email=f'patient{i+1}@example.com',
                first_name=f'Patient{i+1}',
                last_name='Test',
                role='patient',
                language='en',
                age=30 + i*10,
                gender='male' if i % 2 == 0 else 'female',
                region='Kuwait City'
            )
            patient.set_password('patient123')
            db.session.add(patient)
        
        db.session.commit()
        print("✓ Users created")
        
        print("Creating sample hospitals...")
        
        hospitals_data = [
            {
                'name': 'Kuwait Hospital',
                'city': 'Kuwait City',
                'region': 'Kuwait City',
                'latitude': 29.3759,
                'longitude': 47.9774,
                'hospital_type': 'general',
                'services': ['cardiology', 'orthopedics', 'pediatrics', 'emergency'],
                'phone': '+965-1234567',
                'email': 'info@kuwaithouse.com',
                'opening_hours': '24/7',
                'bed_count': 500,
                'emergency_room': True,
                'year_established': 1980
            },
            {
                'name': 'Al-Sabah Hospital',
                'city': 'Salmiya',
                'region': 'Salmiya',
                'latitude': 29.3660,
                'longitude': 47.9661,
                'hospital_type': 'general',
                'services': ['cardiology', 'neurology', 'oncology'],
                'phone': '+965-2345678',
                'email': 'info@alsabah.com',
                'opening_hours': '24/7',
                'bed_count': 400,
                'emergency_room': True,
                'year_established': 1990
            },
            {
                'name': 'Mubarak Al-Kabeer Hospital',
                'city': 'Jabriya',
                'region': 'Jabriya',
                'latitude': 29.3500,
                'longitude': 47.9500,
                'hospital_type': 'specialized',
                'services': ['orthopedics', 'rehabilitation'],
                'phone': '+965-3456789',
                'email': 'info@mubarak.com',
                'opening_hours': '8:00-20:00',
                'bed_count': 200,
                'emergency_room': False,
                'year_established': 2000
            },
            {
                'name': 'Farwaniya Hospital',
                'city': 'Farwaniya',
                'region': 'Farwaniya',
                'latitude': 29.2500,
                'longitude': 47.9000,
                'hospital_type': 'general',
                'services': ['pediatrics', 'obstetrics', 'emergency'],
                'phone': '+965-4567890',
                'email': 'info@farwaniya.com',
                'opening_hours': '24/7',
                'bed_count': 350,
                'emergency_room': True,
                'year_established': 1995
            },
            {
                'name': 'Amiri Hospital',
                'city': 'Kuwait City',
                'region': 'Kuwait City',
                'latitude': 29.3800,
                'longitude': 47.9700,
                'hospital_type': 'specialized',
                'services': ['cardiology', 'neurology', 'intensive care'],
                'phone': '+965-5678901',
                'email': 'info@amiri.com',
                'opening_hours': '24/7',
                'bed_count': 300,
                'emergency_room': True,
                'year_established': 1985
            }
        ]
        
        for hospital_data in hospitals_data:
            hospital = Hospital(**hospital_data)
            db.session.add(hospital)
        
        db.session.commit()
        print("✓ Hospitals created")
        
        print("Creating sample disease hotspots...")
        
        hotspots_data = [
            {
                'disease_name': 'Diabetes',
                'region': 'Kuwait City',
                'city': 'Kuwait City',
                'latitude': 29.3759,
                'longitude': 47.9774,
                'case_count': 5000,
                'prevalence_rate': 15.5,
                'trend': 'increasing',
                'forecast_2026': 16.2,
                'forecast_2027': 16.9,
                'forecast_2028': 17.6,
                'forecast_2029': 18.3,
                'forecast_2030': 19.0,
                'year': 2024,
                'data_source': 'Ministry of Health'
            },
            {
                'disease_name': 'Hypertension',
                'region': 'Salmiya',
                'city': 'Salmiya',
                'latitude': 29.3660,
                'longitude': 47.9661,
                'case_count': 4200,
                'prevalence_rate': 12.8,
                'trend': 'stable',
                'forecast_2026': 12.9,
                'forecast_2027': 13.0,
                'forecast_2028': 13.1,
                'forecast_2029': 13.2,
                'forecast_2030': 13.3,
                'year': 2024,
                'data_source': 'Ministry of Health'
            },
            {
                'disease_name': 'Obesity',
                'region': 'Jabriya',
                'city': 'Jabriya',
                'latitude': 29.3500,
                'longitude': 47.9500,
                'case_count': 3800,
                'prevalence_rate': 11.2,
                'trend': 'increasing',
                'forecast_2026': 12.1,
                'forecast_2027': 13.0,
                'forecast_2028': 13.9,
                'forecast_2029': 14.8,
                'forecast_2030': 15.7,
                'year': 2024,
                'data_source': 'Ministry of Health'
            },
            {
                'disease_name': 'Heart Disease',
                'region': 'Farwaniya',
                'city': 'Farwaniya',
                'latitude': 29.2500,
                'longitude': 47.9000,
                'case_count': 2500,
                'prevalence_rate': 8.5,
                'trend': 'increasing',
                'forecast_2026': 8.8,
                'forecast_2027': 9.1,
                'forecast_2028': 9.4,
                'forecast_2029': 9.7,
                'forecast_2030': 10.0,
                'year': 2024,
                'data_source': 'Ministry of Health'
            },
            {
                'disease_name': 'Asthma',
                'region': 'Kuwait City',
                'city': 'Kuwait City',
                'latitude': 29.3800,
                'longitude': 47.9700,
                'case_count': 1800,
                'prevalence_rate': 6.2,
                'trend': 'decreasing',
                'forecast_2026': 6.0,
                'forecast_2027': 5.8,
                'forecast_2028': 5.6,
                'forecast_2029': 5.4,
                'forecast_2030': 5.2,
                'year': 2024,
                'data_source': 'Ministry of Health'
            }
        ]
        
        for hotspot_data in hotspots_data:
            hotspot = DiseaseHotspot(**hotspot_data)
            db.session.add(hotspot)
        
        db.session.commit()
        print("✓ Disease hotspots created")
        
        print("Creating sample health alerts...")
        
        alerts_data = [
            {
                'alert_type': 'outbreak',
                'title': 'Diabetes Awareness Campaign',
                'description': 'High prevalence of diabetes in Kuwait City. Please get screened.',
                'region': 'Kuwait City',
                'disease': 'Diabetes',
                'severity': 'high',
                'is_active': True,
                'expires_at': datetime.utcnow() + timedelta(days=30)
            },
            {
                'alert_type': 'warning',
                'title': 'Air Quality Alert',
                'description': 'Poor air quality may trigger asthma symptoms.',
                'region': 'Kuwait City',
                'disease': 'Asthma',
                'severity': 'medium',
                'is_active': True,
                'expires_at': datetime.utcnow() + timedelta(days=7)
            }
        ]
        
        for alert_data in alerts_data:
            alert = HealthAlert(**alert_data)
            db.session.add(alert)
        
        db.session.commit()
        print("✓ Health alerts created")
        
        print("\n✓ Database seeded successfully!")
        print("\nSample credentials:")
        print("Admin: admin / admin123")
        print("Healthcare Worker: worker1 / worker123")
        print("Leader: leader1 / leader123")
        print("Patient: patient1 / patient123")

if __name__ == '__main__':
    seed_database()
