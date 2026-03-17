# 📊 Habit Tracker - Full Stack Application

A modern web application for tracking daily, weekly, and monthly habits with real-time analytics, progress charts, and streak tracking.

## 🎯 Features

- **User Authentication** - Secure login and registration
- **Habit Management** - Create, edit, and delete habits of different types
- **Daily Logging** - Quick checkbox-based habit logging
- **Progress Tracking** - Monthly completion percentages and streaks
- **Analytics Dashboard** - Visual charts and statistics
  - Bar charts for habit comparison
  - Pie charts for completion distribution
  - Weekly breakdown analysis
- **Responsive Design** - Works on desktop and mobile
- **Real-time Updates** - Instant progress calculation

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **API**: RESTful API with CORS support

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **HTTP Client**: Axios
- **Charts**: Recharts
- **Date Management**: date-fns
- **Styling**: CSS3

## 📦 Project Structure

```
habit-tracker/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── models.py              # SQLAlchemy models
│   ├── config.py              # Configuration settings
│   └── requirements.txt        # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── App.js             # Main component
│   │   ├── App.css            # Global styles
│   │   ├── index.js           # React entry point
│   │   ├── components/
│   │   │   └── Navigation.js   # Navigation bar
│   │   └── pages/
│   │       ├── LoginPage.js
│   │       ├── RegisterPage.js
│   │       ├── DashboardPage.js
│   │       ├── HabitsPage.js
│   │       └── AnalyticsPage.js
│   ├── public/
│   │   └── index.html
│   └── package.json
│
├── SETUP_GUIDE.md             # Detailed setup instructions
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- PostgreSQL 12+
- VS Code

### 1️⃣ Database Setup

```bash
# Create database and user in PostgreSQL
psql -U postgres
CREATE DATABASE habit_tracker;
CREATE USER habit_user WITH PASSWORD 'habit_password';
GRANT ALL PRIVILEGES ON DATABASE habit_tracker TO habit_user;
```

### 2️⃣ Backend Setup

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Initialize database
python app.py
```

Backend runs on `http://localhost:5000`

### 3️⃣ Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs on `http://localhost:3000`

## 📚 Database Models

### User
```python
- id: Integer (Primary Key)
- email: String (Unique)
- username: String (Unique)
- password_hash: String
- created_at: DateTime
```

### Habit
```python
- id: Integer (Primary Key)
- user_id: Integer (Foreign Key)
- name: String
- description: Text
- type: String (daily/weekly/monthly)
- color: String (hex color)
- category: String
- created_at: DateTime
```

### HabitLog
```python
- id: Integer (Primary Key)
- habit_id: Integer (Foreign Key)
- date: Date
- completed: Boolean
- notes: Text
- created_at: DateTime
```

### StreakData
```python
- id: Integer (Primary Key)
- habit_id: Integer (Foreign Key, Unique)
- current_streak: Integer
- longest_streak: Integer
- last_updated: DateTime
```

## 🔌 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | Create new account |
| POST | `/api/auth/login` | Login user |

### Habits
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/habits` | Get all habits for user |
| POST | `/api/habits` | Create new habit |
| PUT | `/api/habits/{id}` | Update habit |
| DELETE | `/api/habits/{id}` | Delete habit |

### Logging
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/logs` | Get logs for habit |
| POST | `/api/logs` | Create/update log entry |
| PUT | `/api/logs/{id}` | Update log |

### Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/analytics/habit/{id}` | Get habit statistics |
| GET | `/api/analytics/monthly` | Get monthly analytics |
| GET | `/api/analytics/weekly` | Get weekly breakdown |

## 📖 Usage Guide

### 1. Register & Login
- Create a new account on the Register page
- Log in with your credentials

### 2. Create Habits
- Go to "Habits" page
- Click "Add New Habit"
- Fill in details:
  - Habit name (required)
  - Description
  - Type (Daily/Weekly/Monthly)
  - Category
  - Color (visual identifier)

### 3. Log Your Day
- Go to "Dashboard"
- Select the date
- Check off completed habits
- Progress updates in real-time

### 4. View Analytics
- Go to "Analytics"
- Select month/year
- View charts and statistics:
  - Overall monthly progress
  - Top 10 habits ranking
  - Habit-specific details:
    - Current streak
    - Longest streak
    - Completion percentage
    - Weekly breakdown

## 🎨 Customization

### Colors
Modify the CSS variables in `App.css`:
```css
:root {
  --primary-color: #3498db;
  --secondary-color: #2ecc71;
  --danger-color: #e74c3c;
  --warning-color: #f39c12;
  /* ... */
}
```

### API Base URL
Update in `App.js`:
```javascript
const API_BASE = 'http://localhost:5000/api';
```

## 🐛 Troubleshooting

### Common Issues

**Backend won't start**
```bash
# Check if port 5000 is in use
netstat -ano | findstr :5000

# Or change port in app.py
app.run(debug=True, port=5001)
```

**Frontend connection error**
- Ensure backend is running
- Check `REACT_APP_API_URL` in `.env`
- Clear browser cache (Ctrl+Shift+Delete)

**Database connection failed**
- Verify PostgreSQL is running
- Check database URL in `config.py`
- Ensure user has proper permissions

## 📱 Features to Add

- [ ] Email notifications/reminders
- [ ] Dark mode theme
- [ ] Habit templates
- [ ] Export data to CSV/PDF
- [ ] Social sharing
- [ ] Mobile app (React Native)
- [ ] Habit recommendations
- [ ] Calendar view with heatmap
- [ ] Advanced filtering
- [ ] Notes/reflections per log

## 🔐 Security Notes

- Change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Implement JWT for token-based auth
- Add rate limiting to API
- Enable HTTPS in production
- Validate all user inputs server-side

## 📦 Deployment

### Backend (Heroku)
```bash
heroku create your-app-name
git push heroku main
```

### Frontend (Vercel)
```bash
npm install -g vercel
vercel
```

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Support

For issues and questions:
1. Check the troubleshooting section
2. Review SETUP_GUIDE.md for detailed steps
3. Check browser console (F12) for error messages
4. Verify backend is running and accessible

---

**Happy Habit Tracking! 🎉**
