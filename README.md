# Ultimate Health AI Dashboard

A comprehensive full-stack web application for health prediction, disease tracking, and healthcare resource planning in Kuwait.

## Features

### Core Infrastructure
- ✅ **Multi-page Application**: Home, Dashboard, Map, Patient Portal, Healthcare Portal
- ✅ **Role-Based Access Control (RBAC)**: Patient, Healthcare Worker, Leader, Admin roles
- ✅ **Secure Authentication**: Login/Registration with password hashing
- ✅ **Two-Factor Authentication (2FA)**: TOTP-based 2FA with QR code setup
- ✅ **Multilingual Support**: English, Arabic, Hindi, and Urdu
- ✅ **Responsive Design**: Works on mobile, tablet, and desktop

### AI & Predictions
- ✅ **Disease Prediction**: Predict 10+ diseases based on health metrics
- ✅ **Risk Probability**: Display individual disease risk percentages
- ✅ **Risk Explanation**: Simplified feature importance explanation
- ✅ **Health Recommendations**: Personalized prevention tips and lifestyle changes
- ✅ **PDF Report Generation**: Download detailed health reports

### Interactive Map
- ✅ **Hospital Mapping**: Display hospitals with services and hours
- ✅ **Disease Hotspots**: Show disease prevalence by region
- ✅ **Health Score Heatmap**: Color-coded health index by region
- ✅ **Filtering & Search**: Filter by city, type, services
- ✅ **Nearby Hospitals**: Find closest hospitals based on coordinates
- ✅ **Real-time Alerts**: Display active health alerts and outbreaks

### Patient Portal
- ✅ **Health Data Entry**: Manual entry or CSV upload
- ✅ **Prediction History**: View past predictions and trends
- ✅ **Report Download**: Export predictions as PDF
- ✅ **Health Recommendations**: Personalized advice based on predictions
- ✅ **Compliance Tracking**: Track adherence to recommendations

### Healthcare Worker/Leader Portal
- ✅ **Aggregated Data**: View disease data by region and time
- ✅ **Regional Analysis**: Detailed health metrics by region
- ✅ **Resource Planning**: Identify areas needing more healthcare facilities
- ✅ **Disparity Analysis**: Analyze health disparities by demographics
- ✅ **Policy Recommendations**: AI-generated policy suggestions
- ✅ **What-If Scenarios**: Simulate intervention outcomes

### API
- ✅ **RESTful API**: Token-based authentication
- ✅ **Hospital Data**: Access hospital information
- ✅ **Disease Data**: Get disease hotspots and forecasts
- ✅ **Alerts**: Retrieve active health alerts
- ✅ **Bulk Operations**: Process multiple records
- ✅ **Research Data**: Anonymized data for researchers

## Technology Stack

### Backend
- **Framework**: Flask 2.3.3
- **Database**: SQLAlchemy with SQLite (configurable)
- **Authentication**: Flask-Login, JWT, TOTP 2FA
- **ML/AI**: scikit-learn, joblib
- **PDF Generation**: ReportLab
- **Geospatial**: Folium, GeoPy

### Frontend
- **HTML/CSS/JavaScript**: Responsive web interface
- **Mapping**: Folium for interactive maps
- **Charts**: Plotly for data visualization

### DevOps
- **Server**: Gunicorn
- **CORS**: Flask-CORS for API access
- **Environment**: Python 3.11+

## Installation

### Prerequisites
- Python 3.11+
- pip (Python package manager)
- Git

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd health_ai_dashboard
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create environment file**
   ```bash
   cp .env.example .env
   ```

5. **Seed the database with sample data**
   ```bash
   python seed_data.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

   The application will be available at `http://localhost:5000`

## Usage

### Sample Credentials

After seeding the database, use these credentials to log in:

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Healthcare Worker | worker1 | worker123 |
| Leader | leader1 | leader123 |
| Patient | patient1 | patient123 |

### API Usage

1. **Get Authentication Token**
   ```bash
   curl -X POST http://localhost:5000/auth/login \
     -H "Content-Type: application/json" \
     -d '{"username": "admin", "password": "admin123"}'
   ```

2. **Use Token for API Requests**
   ```bash
   curl -X GET http://localhost:5000/api/v1/hospitals \
     -H "Authorization: Bearer <token>"
   ```

3. **Access API Documentation**
   ```
   GET /api/v1/documentation
   ```

## Project Structure

```
health_ai_dashboard/
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── requirements.txt            # Python dependencies
├── seed_data.py               # Database seeding script
├── README.md                  # This file
├── routes/
│   ├── auth.py               # Authentication routes
│   ├── dashboard.py          # Dashboard routes
│   ├── map.py                # Map routes
│   ├── patient_portal.py     # Patient portal routes
│   ├── healthcare_portal.py  # Healthcare worker/leader routes
│   └── api.py                # API routes
├── utils/
│   ├── auth.py               # JWT, 2FA, RBAC utilities
│   ├── prediction.py         # AI prediction model
│   ├── translations.py       # Multilingual translations
│   └── pdf_report.py         # PDF report generation
├── ml_models/
│   ├── health_prediction_model.pkl  # Trained ML model
│   └── scaler.pkl                   # Feature scaler
├── static/
│   ├── css/                  # Stylesheets
│   └── js/                   # JavaScript files
├── templates/
│   └── ...                   # HTML templates
└── uploads/                  # User-uploaded files
```

## Configuration

### Environment Variables

Edit `.env` file to configure:

```env
FLASK_ENV=development
FLASK_APP=app.py
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///health_dashboard.db
JWT_SECRET_KEY=your-jwt-secret-key
DEBUG=True
ENABLE_2FA=True
GOOGLE_MAPS_API_KEY=your-google-maps-api-key
```

### Database

The application uses SQLite by default. To use PostgreSQL or MySQL:

```env
DATABASE_URL=postgresql://user:password@localhost/health_dashboard
DATABASE_URL=mysql://user:password@localhost/health_dashboard
```

## Deployment

### Using Gunicorn

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Build and run:

```bash
docker build -t health-ai-dashboard .
docker run -p 5000:5000 health-ai-dashboard
```

### Cloud Deployment

#### Heroku
```bash
heroku create health-ai-dashboard
git push heroku main
heroku run python seed_data.py
```

#### AWS/Azure/GCP
Use the provided `requirements.txt` and deploy as a standard Flask application.

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `POST /auth/logout` - Logout user
- `POST /auth/enable-2fa` - Enable 2FA
- `POST /auth/verify-2fa` - Verify 2FA code
- `GET /auth/profile` - Get user profile
- `PUT /auth/profile` - Update user profile

### Dashboard
- `GET /dashboard/overview` - Get dashboard overview
- `GET /dashboard/health-records` - Get health records
- `POST /dashboard/health-records` - Create health record
- `POST /dashboard/predict` - Generate prediction
- `GET /dashboard/predictions` - Get predictions
- `GET /dashboard/statistics` - Get statistics

### Map
- `GET /map/hospitals` - Get hospitals
- `GET /map/disease-hotspots` - Get disease hotspots
- `GET /map/alerts` - Get health alerts
- `POST /map/nearby-hospitals` - Find nearby hospitals
- `GET /map/health-score/<region>` - Get regional health score

### Patient Portal
- `GET /patient/dashboard` - Patient dashboard
- `POST /patient/upload` - Upload health data
- `GET /patient/my-reports` - Get patient reports
- `GET /patient/health-history` - Get health history
- `GET /patient/recommendations` - Get recommendations

### Healthcare Portal
- `GET /healthcare/dashboard` - Healthcare dashboard
- `GET /healthcare/disease-data` - Get disease data
- `GET /healthcare/regional-analysis/<region>` - Regional analysis
- `GET /healthcare/resource-planning` - Resource planning
- `GET /healthcare/disparities` - Disparity analysis
- `GET /healthcare/policy-recommendations` - Policy recommendations

### API
- `GET /api/v1/hospitals` - Get hospitals (API)
- `GET /api/v1/disease-hotspots` - Get disease hotspots (API)
- `GET /api/v1/alerts` - Get alerts (API)
- `GET /api/v1/statistics/regional` - Regional statistics (API)
- `GET /api/v1/forecast/<region>/<disease>` - Disease forecast (API)

## Testing

### Run Unit Tests
```bash
pytest tests/
```

### Manual Testing
1. Register a new user
2. Log in with credentials
3. Enter health data
4. Generate predictions
5. Download PDF report
6. Explore the map
7. Check healthcare portal features

## Troubleshooting

### Database Issues
```bash
# Reset database
rm health_dashboard.db
python seed_data.py
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Port Already in Use
```bash
# Use a different port
python app.py --port 5001
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the development team.

## Disclaimer

This application is designed for educational and demonstration purposes. The AI predictions are based on a simplified model and should not be used as a substitute for professional medical advice. Always consult with qualified healthcare professionals for medical decisions.

---

**Version**: 1.0.0  
**Last Updated**: November 2024  
**Developed by**: Health AI Dashboard Team
