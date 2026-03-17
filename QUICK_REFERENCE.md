# ⚡ QUICK REFERENCE - HABIT TRACKER

## 🚀 QUICK START (Copy & Paste)

### Setup PostgreSQL (Run Once)
```powershell
psql -U postgres
```
Then paste this:
```sql
CREATE DATABASE habit_tracker;
CREATE USER habit_user WITH PASSWORD 'habit_password';
ALTER ROLE habit_user SET client_encoding TO 'utf8';
ALTER ROLE habit_user SET default_transaction_isolation TO 'read committed';
GRANT ALL PRIVILEGES ON DATABASE habit_tracker TO habit_user;
\q
```

### Setup Backend (Run Once)
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Setup Frontend (Run Once)
```powershell
cd frontend
npm install
npm start
```

---

## 📋 IMPORTANT COMMANDS

### Backend Commands
```powershell
# Activate virtual environment
.\venv\Scripts\activate

# Deactivate virtual environment
deactivate

# Install dependencies
pip install -r requirements.txt

# Upgrade dependencies
pip install --upgrade pip

# Run Flask app
python app.py

# Reset database
python
> from app import app, db
> with app.app_context():
>   db.drop_all()
>   db.create_all()
> exit()
```

### Frontend Commands
```powershell
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm build

# Clear npm cache
npm cache clean --force

# Install specific package
npm install axios

# Update all packages
npm update
```

### PostgreSQL Commands
```powershell
# Connect to database
psql -U habit_user -d habit_tracker

# List all databases
\l

# List all tables
\dt

# Describe table
\d table_name

# Exit PostgreSQL
\q

# Backup database
pg_dump -U habit_user -d habit_tracker > backup.sql

# Restore database
psql -U habit_user -d habit_tracker < backup.sql
```

---

## 🔗 IMPORTANT URLS

```
Frontend:     http://localhost:3000
Backend API:  http://localhost:5000/api
PostgreSQL:   localhost:5432
```

## 🔐 DEFAULT CREDENTIALS

```
PostgreSQL User:    habit_user
PostgreSQL Pass:    habit_password
PostgreSQL Host:    localhost
Database Name:      habit_tracker
```

## 📁 FILE LOCATIONS

```
Backend Port:       5000
Frontend Port:      3000
Virtual Env:        backend/venv/
Node Modules:       frontend/node_modules/
Database:           PostgreSQL (local)
```

---

## 📊 API ENDPOINTS CHEAT SHEET

### Auth
```
POST /api/auth/register
  { "email": "user@email.com", "password": "pass", "username": "user" }

POST /api/auth/login
  { "email": "user@email.com", "password": "pass" }
```

### Habits
```
GET /api/habits?user_id=1
GET /api/habits/{id}
POST /api/habits
  { "user_id": 1, "name": "Exercise", "type": "daily", "color": "#3498db" }
PUT /api/habits/{id}
  { "name": "New Name", "color": "#2ecc71" }
DELETE /api/habits/{id}
```

### Logs
```
GET /api/logs?habit_id=1&start_date=2026-01-01&end_date=2026-01-31
POST /api/logs
  { "habit_id": 1, "date": "2026-03-17", "completed": true, "notes": "" }
PUT /api/logs/{id}
  { "completed": false, "notes": "Update notes" }
```

### Analytics
```
GET /api/analytics/habit/1
GET /api/analytics/monthly?user_id=1&month=3&year=2026
GET /api/analytics/weekly?habit_id=1
```

---

## 🎨 KEY CSS CLASSES

```css
.container       - Main page container
.card            - Content card
.btn             - Button (+ .btn-primary, .btn-secondary, .btn-danger)
.grid            - Responsive grid
.progress-bar    - Progress bar
.stat-box        - Statistics box
.alert           - Alert message
.form-group      - Form field group
.page-title      - Page title
```

---

## 🔗 PORTS & SERVICES

| Service | Port | Command |
|---------|------|---------|
| React Frontend | 3000 | `npm start` |
| Flask Backend | 5000 | `python app.py` |
| PostgreSQL | 5432 | Service auto |

---

## 🐛 QUICK TROUBLESHOOTING

### Port already in use?
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Virtual env not activating?
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\activate
```

### npm modules broken?
```powershell
rm -r node_modules package-lock.json
npm cache clean --force
npm install
```

### Database connection failed?
```powershell
# Test PostgreSQL connection
psql -U habit_user -d habit_tracker

# Or in Python
python
> import psycopg2
> conn = psycopg2.connect(database="habit_tracker", user="habit_user", password="habit_password", host="localhost")
> print("Connected!")
```

---

## ✅ STARTUP CHECKLIST

- [ ] PostgreSQL service running
- [ ] Database created (`habit_tracker`)
- [ ] Backend venv activated
- [ ] Backend dependencies installed
- [ ] Backend running on 5000
- [ ] Frontend dependencies installed
- [ ] Frontend running on 3000
- [ ] Can access http://localhost:3000
- [ ] Backend responding at /api/auth/register

---

## 📦 DEPENDENCIES

### Backend (requirements.txt)
```
Flask==2.3.2
Flask-CORS==4.0.0
Flask-SQLAlchemy==3.0.5
SQLAlchemy==2.0.19
psycopg2-binary==2.9.6
python-dotenv==1.0.0
Werkzeug==2.3.6
```

### Frontend (package.json)
```
react: ^18.2.0
react-dom: ^18.2.0
axios: ^1.4.0
recharts: ^2.7.2
react-router-dom: ^6.11.0
date-fns: ^2.30.0
react-scripts: 5.0.1
```

---

## 🎯 TYPICAL WORKFLOW

### Daily Development
```powershell
# Terminal 1 - Backend
cd backend
.\venv\Scripts\activate
python app.py

# Terminal 2 - Frontend (Ctrl+Shift+`)
cd frontend
npm start
```

### Making Changes
1. Edit React files → Auto-refresh on port 3000
2. Edit Flask files → Restart Flask (Ctrl+C, python app.py)
3. Edit CSS → Auto-refresh immediately

### Testing New Habit
1. Go to http://localhost:3000/register
2. Create account
3. Go to /habits → Create habit
4. Go to /dashboard → Log today
5. Go to /analytics → View stats

---

## 🚀 ADVANCED COMMANDS

### Reset Everything
```powershell
# Kill all Node processes
taskkill /F /IM node.exe

# Kill Flask
Ctrl+C in backend terminal

# Stop PostgreSQL (if needed)
services.msc → PostgreSQL → Stop

# Restart PostgreSQL
services.msc → PostgreSQL → Start
```

### Database Backup
```powershell
pg_dump -U habit_user -d habit_tracker > habit_backup.sql
```

### Database Restore
```powershell
psql -U habit_user -d habit_tracker < habit_backup.sql
```

### View Database
```powershell
psql -U habit_user -d habit_tracker
SELECT * FROM users;
SELECT * FROM habits;
SELECT * FROM habit_logs;
SELECT * FROM streak_data;
\q
```

---

## 📧 ENVIRONMENT VARIABLES

Create `.env` file in root:
```
DATABASE_URL=postgresql://habit_user:habit_password@localhost:5432/habit_tracker
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key
REACT_APP_API_URL=http://localhost:5000/api
```

---

## 🎯 WHAT TO EDIT

### Change API URL
Edit `App.js` line 10:
```javascript
const API_BASE = 'http://localhost:5000/api';
```

### Change Database Credentials
Edit `config.py` line 5:
```python
SQLALCHEMY_DATABASE_URI = 'postgresql://user:pass@host:5432/db'
```

### Change Flask Port
Edit `app.py` last line:
```python
app.run(debug=True, port=5001)  # Change 5000 to 5001
```

### Change React Port
Create `.env` in frontend:
```
PORT=3001
```

---

## 📱 DEFAULT COLORS

```
Primary:   #3498db (Blue)
Success:   #2ecc71 (Green)
Danger:    #e74c3c (Red)
Warning:   #f39c12 (Orange)
Light BG:  #ecf0f1 (Light Gray)
Dark Text: #2c3e50 (Dark Blue-Gray)
```

---

## 🔍 USEFUL DEBUG URLS

```
http://localhost:3000/login          - Login page
http://localhost:3000/register       - Register page
http://localhost:3000/dashboard      - Main dashboard
http://localhost:3000/habits         - Habits management
http://localhost:3000/analytics      - Analytics page

http://localhost:5000/               - Flask home
http://localhost:5000/api/habits     - API habits
```

---

## 💾 QUICK SAVE LOCATIONS

- Backend code: `habit-tracker/backend/`
- Frontend code: `habit-tracker/frontend/src/`
- Database: PostgreSQL local machine
- Node modules: `habit-tracker/frontend/node_modules/` (auto-created)
- Venv: `habit-tracker/backend/venv/` (auto-created)

---

**Last Updated:** March 2026
**Version:** 1.0.0
**Status:** Production Ready ✅
