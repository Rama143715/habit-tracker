# Habit Tracker - Complete Setup Guide

A full-stack web application for tracking daily, weekly, and monthly habits with analytics and progress tracking.

## Project Structure

```
habit-tracker/
├── backend/
│   ├── app.py
│   ├── models.py
│   ├── config.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── components/
│   │   │   └── Navigation.js
│   │   └── pages/
│   │       ├── LoginPage.js
│   │       ├── RegisterPage.js
│   │       ├── DashboardPage.js
│   │       ├── HabitsPage.js
│   │       └── AnalyticsPage.js
│   └── package.json
└── README.md
```

## Prerequisites

- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 14+** - [Download](https://nodejs.org/)
- **PostgreSQL** - [Download](https://www.postgresql.org/download/)
- **VS Code** - [Download](https://code.visualstudio.com/)
- **Git** (optional)

## Step 1: Set Up PostgreSQL Database

### Windows:

1. **Install PostgreSQL**
   - Download from https://www.postgresql.org/download/windows/
   - Run the installer and remember your password for the `postgres` user
   - Select default port: `5432`

2. **Create Database and User**
   - Open **pgAdmin** (comes with PostgreSQL) or use PowerShell:
   
   ```powershell
   psql -U postgres
   ```
   
   Then run:
   
   ```sql
   CREATE DATABASE habit_tracker;
   CREATE USER habit_user WITH PASSWORD 'habit_password';
   ALTER ROLE habit_user SET client_encoding TO 'utf8';
   ALTER ROLE habit_user SET default_transaction_isolation TO 'read committed';
   ALTER ROLE habit_user SET default_transaction_deferrable TO on;
   GRANT ALL PRIVILEGES ON DATABASE habit_tracker TO habit_user;
   \q
   ```

3. **Verify Connection**
   ```powershell
   psql -U habit_user -d habit_tracker
   ```

## Step 2: Set Up Backend (Flask)

### 1. Create Backend Directory

```powershell
cd C:\Users\YourUsername\Documents
mkdir habit-tracker
cd habit-tracker
mkdir backend
cd backend
```

### 2. Copy Backend Files

Copy these files into `backend/`:
- `app.py`
- `models.py`
- `config.py`
- `requirements.txt`

### 3. Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\activate
```

You should see `(venv)` in your terminal.

### 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 5. Update Database URL (if needed)

Edit `config.py`:
```python
SQLALCHEMY_DATABASE_URI = 'postgresql://habit_user:habit_password@localhost:5432/habit_tracker'
```

### 6. Initialize Database

```powershell
python
```

Then in Python shell:
```python
from app import app, db
with app.app_context():
    db.create_all()
    print("Database created!")
exit()
```

### 7. Run Backend

```powershell
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

**Keep this terminal open!**

## Step 3: Set Up Frontend (React)

### 1. Open New Terminal in VS Code

In VS Code: `Ctrl + Shift + `` (backtick) to open new terminal

### 2. Create React App

```powershell
cd ..
npx create-react-app frontend
cd frontend
```

This takes ~2-3 minutes.

### 3. Copy Frontend Files

Copy these files into `frontend/src/`:

- `App.js`
- `App.css`
- Create folder `components/` and add:
  - `Navigation.js`
- Create folder `pages/` and add:
  - `LoginPage.js`
  - `RegisterPage.js`
  - `DashboardPage.js`
  - `HabitsPage.js`
  - `AnalyticsPage.js`

### 4. Update package.json

Add these to dependencies in `frontend/package.json`:

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "axios": "^1.4.0",
    "recharts": "^2.7.2",
    "react-router-dom": "^6.11.0",
    "date-fns": "^2.30.0",
    "react-scripts": "5.0.1"
  }
}
```

### 5. Install Dependencies

```powershell
npm install
```

### 6. Create .env File

In `frontend/` folder, create `.env`:

```
REACT_APP_API_URL=http://localhost:5000/api
```

### 7. Run Frontend

```powershell
npm start
```

React should open at `http://localhost:3000`

## Step 4: Test the Application

1. **Register New Account**
   - Go to http://localhost:3000/register
   - Create an account
   - You'll be redirected to dashboard

2. **Create Habits**
   - Go to "Habits" page
   - Click "Add New Habit"
   - Create 3-4 habits (daily, weekly)

3. **Log Daily Progress**
   - Go to "Dashboard"
   - Check off completed habits
   - Use date navigation

4. **View Analytics**
   - Go to "Analytics"
   - Select month/year
   - See charts and statistics

## Troubleshooting

### Backend Issues

**Port 5000 already in use:**
```powershell
# Find and kill the process
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**PostgreSQL connection error:**
```powershell
# Test connection
psql -U habit_user -d habit_tracker -h localhost
```

**Import errors:**
```powershell
# Reinstall packages
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Frontend Issues

**npm ERR! code ERESOLVE:**
```powershell
npm install --legacy-peer-deps
```

**Port 3000 already in use:**
```powershell
# Kill the process
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

**Blank page/API errors:**
- Make sure backend is running on port 5000
- Check browser console (F12) for errors
- Verify `.env` file is created

## File Organization in VS Code

Recommended VS Code extensions:
- **Python** - Microsoft
- **ES7+ React/Redux/React-Native snippets** - dsznajder.es7-react-js-snippets
- **Thunder Client** or **Postman** (for API testing)

## Next Steps

Once running:

1. **Test API endpoints** with Thunder Client/Postman:
   - POST `/api/auth/register`
   - GET `/api/habits?user_id=1`
   - POST `/api/logs`

2. **Add Features:**
   - Email notifications
   - Dark mode
   - Export data to CSV
   - Habit reminders

3. **Deploy:**
   - Backend: Heroku, Railway, or Render
   - Frontend: Vercel or Netlify

## Database Schema

```
users
├── id (PK)
├── email (UNIQUE)
├── username
├── password_hash
└── created_at

habits
├── id (PK)
├── user_id (FK)
├── name
├── description
├── type (daily/weekly/monthly)
├── color
├── category
└── created_at

habit_logs
├── id (PK)
├── habit_id (FK)
├── date
├── completed
├── notes
└── created_at

streak_data
├── id (PK)
├── habit_id (FK, UNIQUE)
├── current_streak
├── longest_streak
└── last_updated
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Login

### Habits
- `GET /api/habits?user_id=1` - Get all habits
- `POST /api/habits` - Create habit
- `PUT /api/habits/{id}` - Update habit
- `DELETE /api/habits/{id}` - Delete habit

### Logging
- `GET /api/logs?habit_id=1` - Get logs for habit
- `POST /api/logs` - Create log entry
- `PUT /api/logs/{id}` - Update log

### Analytics
- `GET /api/analytics/habit/{id}` - Get habit stats
- `GET /api/analytics/monthly` - Get monthly stats
- `GET /api/analytics/weekly` - Get weekly stats

## Environment Variables

### Backend (.env in backend folder)
```
DATABASE_URL=postgresql://habit_user:habit_password@localhost:5432/habit_tracker
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
```

### Frontend (.env in frontend folder)
```
REACT_APP_API_URL=http://localhost:5000/api
```

## Quick Start Commands

**Terminal 1 - Backend:**
```powershell
cd backend
.\venv\Scripts\activate
python app.py
```

**Terminal 2 - Frontend:**
```powershell
cd frontend
npm start
```

Visit `http://localhost:3000` ✨

---

**Need help?** Check the error messages carefully - they usually point to the exact issue!
