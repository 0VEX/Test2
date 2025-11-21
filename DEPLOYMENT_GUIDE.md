# Deployment Guide - Ultimate Health AI Dashboard

This guide provides step-by-step instructions for deploying the Ultimate Health AI Dashboard to various platforms.

## Table of Contents
1. [Local Development Setup](#local-development-setup)
2. [Docker Deployment](#docker-deployment)
3. [Heroku Deployment](#heroku-deployment)
4. [AWS Deployment](#aws-deployment)
5. [GitHub Setup](#github-setup)
6. [Troubleshooting](#troubleshooting)

---

## Local Development Setup

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Git
- Virtual environment tool (venv)

### Step 1: Clone and Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/health_ai_dashboard.git
cd health_ai_dashboard

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Seed database
python3 seed_data.py

# Run the application
python3 app.py
```

The application will be available at `http://localhost:5000`

### Step 2: Access the Application

Use these test credentials:
- **Admin**: admin / admin123
- **Healthcare Worker**: worker1 / worker123
- **Leader**: leader1 / leader123
- **Patient**: patient1 / patient123

---

## Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose (optional)

### Using Docker Compose (Recommended)

```bash
# Build and run with Docker Compose
docker-compose up -d

# Access the application
# Web: http://localhost:5000
# Database: localhost:5432

# View logs
docker-compose logs -f web

# Stop containers
docker-compose down
```

### Using Docker Only

```bash
# Build the image
docker build -t health-ai-dashboard .

# Run the container
docker run -p 5000:5000 \
  -e FLASK_ENV=production \
  -e SECRET_KEY=your-secret-key \
  health-ai-dashboard

# Access at http://localhost:5000
```

---

## Heroku Deployment

### Prerequisites
- Heroku account
- Heroku CLI installed

### Step 1: Prepare for Deployment

```bash
# Login to Heroku
heroku login

# Create a new Heroku app
heroku create health-ai-dashboard

# Add PostgreSQL database
heroku addons:create heroku-postgresql:hobby-dev

# Set environment variables
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
```

### Step 2: Deploy

```bash
# Deploy to Heroku
git push heroku main

# Run database seeding
heroku run python3 seed_data.py

# View logs
heroku logs --tail

# Open the application
heroku open
```

### Step 3: Monitor

```bash
# Check app status
heroku ps

# View config variables
heroku config

# Scale dynos if needed
heroku ps:scale web=2
```

---

## AWS Deployment

### Option 1: Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize Elastic Beanstalk
eb init -p python-3.11 health-ai-dashboard

# Create environment
eb create health-ai-dashboard-env

# Deploy
eb deploy

# Open application
eb open

# View logs
eb logs
```

### Option 2: EC2 + RDS

#### Step 1: Launch EC2 Instance

```bash
# SSH into instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y
sudo yum install python3 python3-pip git -y

# Clone repository
git clone https://github.com/yourusername/health_ai_dashboard.git
cd health_ai_dashboard

# Create virtual environment and install
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Step 2: Setup RDS Database

```bash
# Update .env with RDS connection string
DATABASE_URL=postgresql://username:password@rds-endpoint:5432/health_dashboard
```

#### Step 3: Run Application

```bash
# Using Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or with systemd service
sudo nano /etc/systemd/system/health-dashboard.service
```

Create systemd service file:

```ini
[Unit]
Description=Health AI Dashboard
After=network.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/health_ai_dashboard
Environment="PATH=/home/ec2-user/health_ai_dashboard/venv/bin"
ExecStart=/home/ec2-user/health_ai_dashboard/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable health-dashboard
sudo systemctl start health-dashboard
```

---

## GitHub Setup

### Step 1: Create Repository

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Ultimate Health AI Dashboard"

# Add remote repository
git remote add origin https://github.com/yourusername/health_ai_dashboard.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 2: Setup GitHub Actions (Optional CI/CD)

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Heroku

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Deploy to Heroku
      uses: akhileshns/heroku-deploy@v3.12.12
      with:
        heroku_api_key: ${{ secrets.HEROKU_API_KEY }}
        heroku_app_name: "health-ai-dashboard"
        heroku_email: "your-email@example.com"
```

### Step 3: Setup Secrets

```bash
# Add secrets to GitHub
# Settings > Secrets > New repository secret

# Required secrets:
# - HEROKU_API_KEY
# - DATABASE_URL (if using external database)
# - SECRET_KEY
```

---

## Production Checklist

Before deploying to production:

- [ ] Update `SECRET_KEY` in `.env` with a strong random value
- [ ] Set `FLASK_ENV=production`
- [ ] Disable `DEBUG=False`
- [ ] Setup a production database (PostgreSQL recommended)
- [ ] Configure HTTPS/SSL certificate
- [ ] Setup email service for notifications
- [ ] Configure backup strategy for database
- [ ] Setup monitoring and logging
- [ ] Configure CORS for your domain
- [ ] Setup rate limiting
- [ ] Enable CSRF protection
- [ ] Review security headers
- [ ] Test all features in staging environment

---

## Environment Variables Reference

```env
# Flask Configuration
FLASK_ENV=production
FLASK_APP=app.py
DEBUG=False

# Security
SECRET_KEY=your-very-secure-random-key-here
JWT_SECRET_KEY=your-jwt-secret-key

# Database
DATABASE_URL=postgresql://user:password@localhost/health_dashboard

# Features
ENABLE_2FA=True

# Optional: Google Maps API
GOOGLE_MAPS_API_KEY=your-api-key

# Optional: Email Service
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

---

## Monitoring and Maintenance

### Database Backups

```bash
# PostgreSQL backup
pg_dump health_dashboard > backup_$(date +%Y%m%d).sql

# Restore from backup
psql health_dashboard < backup_20240101.sql
```

### Log Monitoring

```bash
# View application logs
tail -f /var/log/health-dashboard/app.log

# Archive old logs
gzip /var/log/health-dashboard/app.log.*
```

### Performance Monitoring

- Monitor CPU and memory usage
- Track database query performance
- Monitor API response times
- Setup alerts for errors

---

## Troubleshooting

### Application Won't Start

```bash
# Check Python version
python3 --version  # Should be 3.11+

# Verify dependencies
pip list

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check for syntax errors
python3 -m py_compile app.py
```

### Database Connection Issues

```bash
# Test database connection
python3 -c "from app import db; print(db.engine.url)"

# Check database credentials
echo $DATABASE_URL

# Verify database exists
psql -U user -d health_dashboard -c "SELECT 1"
```

### Port Already in Use

```bash
# Find process using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>

# Or use different port
python3 app.py --port 5001
```

### Permission Denied Errors

```bash
# Fix file permissions
chmod +x app.py
chmod 755 uploads/

# Fix directory ownership
sudo chown -R www-data:www-data /var/www/health-dashboard
```

---

## Support and Documentation

- **README**: See README.md for feature overview
- **API Documentation**: GET /api/v1/documentation
- **Issues**: Report issues on GitHub
- **Contributing**: See CONTRIBUTING.md for guidelines

---

**Last Updated**: November 2024
