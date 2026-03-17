# 🏗️ SYSTEM ARCHITECTURE & FLOW

## 📐 OVERALL ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT BROWSER                          │
│                      http://localhost:3000                      │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                        React App (Frontend)
                                 │
                ┌────────────────────────────────┐
                │  React Pages & Components      │
                │  ├─ LoginPage                  │
                │  ├─ RegisterPage               │
                │  ├─ DashboardPage              │
                │  ├─ HabitsPage                 │
                │  ├─ AnalyticsPage              │
                │  └─ Navigation                 │
                └────────────────────────────────┘
                                 │
                            HTTP/REST
                         (Axios Requests)
                                 │
┌────────────────────────────────────────────────────────────────┐
│                  FLASK API SERVER                             │
│                  http://localhost:5000                        │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  API Routes                                            │  │
│  │  ├─ /api/auth/* (Login, Register)                     │  │
│  │  ├─ /api/habits/* (CRUD habits)                       │  │
│  │  ├─ /api/logs/* (Log entries)                         │  │
│  │  └─ /api/analytics/* (Stats & Charts)                 │  │
│  └────────────────────────────────────────────────────────┘  │
│                         │                                      │
│                    SQLAlchemy ORM                              │
│                         │                                      │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  Database Models                                       │  │
│  │  ├─ User                                              │  │
│  │  ├─ Habit                                             │  │
│  │  ├─ HabitLog                                          │  │
│  │  └─ StreakData                                        │  │
│  └────────────────────────────────────────────────────────┘  │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                         PostgreSQL
                                 │
┌────────────────────────────────────────────────────────────────┐
│              DATABASE (PostgreSQL)                             │
│              localhost:5432/habit_tracker                      │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  Tables                                                │  │
│  │  ├─ users                                              │  │
│  │  ├─ habits                                             │  │
│  │  ├─ habit_logs                                         │  │
│  │  └─ streak_data                                        │  │
│  └────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────┘
```

---

## 🔄 DATA FLOW EXAMPLES

### 1️⃣ USER REGISTRATION FLOW

```
User enters email/password
           │
           ▼
    React Form Submit
           │
           ▼
  axios.post('/api/auth/register')
           │
           ▼
    Flask @app.route('/api/auth/register')
           │
           ▼
  Check if email exists
           │
     ┌─────┴─────┐
     │ (exists)  │ (new user)
     ▼           ▼
  Error      Hash Password
             │
             ▼
        Create User Object
             │
             ▼
        Save to PostgreSQL
             │
             ▼
        Return user data
             │
             ▼
    Store in localStorage
             │
             ▼
    Redirect to /dashboard
             │
             ▼
    App renders Dashboard
```

### 2️⃣ CREATE HABIT FLOW

```
User fills habit form
  (name, type, color, etc)
           │
           ▼
    Submit Form
           │
           ▼
  axios.post('/api/habits')
           │
           ▼
    Flask receives request
           │
           ▼
    Create Habit object
    ├─ user_id: 1
    ├─ name: "Exercise"
    ├─ type: "daily"
    ├─ color: "#3498db"
    └─ category: "Health"
           │
           ▼
    Save to habits table
           │
           ▼
    Create StreakData (0/0)
           │
           ▼
    Return habit data
           │
           ▼
    Update UI
           │
           ▼
  Show in HabitsPage list
```

### 3️⃣ LOG HABIT FLOW

```
User clicks checkbox on Dashboard
           │
           ▼
    Toggle completed state
           │
           ▼
  axios.post('/api/logs')
  {
    "habit_id": 1,
    "date": "2026-03-17",
    "completed": true
  }
           │
           ▼
    Flask receives request
           │
           ▼
    Check if log exists for date
       │
    ┌──┴──┐
    │ (Y) │ (N)
    ▼     ▼
  Update Create
    │     │
    └──┬──┘
       │
       ▼
    Save to habit_logs
       │
       ▼
    Calculate streak
    ├─ Count consecutive days
    ├─ Update current_streak
    └─ Update longest_streak
       │
       ▼
    Return log data
       │
       ▼
    Update UI
       │
       ▼
   Refresh analytics
```

### 4️⃣ ANALYTICS CALCULATION FLOW

```
User selects month/year on Analytics page
           │
           ▼
  axios.get('/api/analytics/monthly')
           │
           ▼
    Flask analytics endpoint
           │
           ▼
    Get all user habits
           │
           ▼
    For each habit:
    ├─ Get all logs for month
    ├─ Count total logs
    ├─ Count completed logs
    ├─ Calculate percentage
    └─ Get streak from StreakData
           │
           ▼
    Calculate overall percentage
    (total_completed / total_logs)
           │
           ▼
    Sort habits by percentage
           │
           ▼
    Return top 10 habits
           │
           ▼
    Frontend receives data
           │
           ▼
    Recharts renders charts
    ├─ Bar chart
    ├─ Pie chart
    └─ Table
           │
           ▼
    User sees analytics
```

---

## 🗄️ DATABASE RELATIONSHIPS

```
┌─────────────────────────────────┐
│        USERS TABLE              │
│  id (PK)                        │
│  email (UNIQUE)                 │
│  username (UNIQUE)              │
│  password_hash                  │
│  created_at                     │
└──────────────┬──────────────────┘
               │
               │ One User has Many Habits
               │ (FK: user_id)
               │
┌──────────────▼──────────────────┐
│      HABITS TABLE               │
│  id (PK)                        │
│  user_id (FK) ──────────┐       │
│  name                   │       │
│  description            │       │
│  type                   │       │
│  color                  │       │
│  category               │       │
│  created_at             │       │
└──────────────┬──────────┼───────┘
               │          │
    ┌──────────┴──┐      │ One Habit has Many Logs
    │             │      │ (FK: habit_id)
    │             │      │
    │  ┌──────────▼──────────────────┐
    │  │   HABIT_LOGS TABLE          │
    │  │  id (PK)                    │
    │  │  habit_id (FK)              │
    │  │  date                       │
    │  │  completed                  │
    │  │  notes                      │
    │  │  created_at                 │
    │  │  UNIQUE(habit_id, date)     │
    │  └─────────────────────────────┘
    │
    │ One Habit has One Streak
    │ (FK: habit_id, UNIQUE)
    │
    └──────────────────────────────────┐
                                       │
┌──────────────────────────────────────▼─┐
│    STREAK_DATA TABLE                  │
│  id (PK)                              │
│  habit_id (FK, UNIQUE)                │
│  current_streak                       │
│  longest_streak                       │
│  last_updated                         │
└─────────────────────────────────────────┘
```

---

## 🔐 AUTHENTICATION FLOW

```
┌─────────────────────────────────┐
│   USER NOT LOGGED IN            │
│   localStorage.user = null      │
└────────────────┬────────────────┘
                 │
         Visit /dashboard
                 │
                 ▼
    ┌─────────────────────────┐
    │ Check localStorage      │
    │ user exists?            │
    └────┬────────────┬───────┘
         │ (null)     │ (exists)
         ▼           ▼
    Redirect    Store in state
    to /login    │
                 ▼
         ┌──────────────────┐
         │ Render Protected │
         │ Page             │
         └──────────────────┘
                 │
                 ▼
    ┌─────────────────────────┐
    │ USER LOGGED IN          │
    │ state.user = userData   │
    └─────────────────────────┘
```

---

## 📊 HABIT LOGGING FREQUENCY

```
User Interaction Timeline
│
├─ LOGIN (once per session)
│   └─> Store token/user data
│
├─ CREATE HABIT (setup phase)
│   └─> Habit persists forever
│
├─ DAILY LOGGING (daily use)
│   ├─> Morning: Check off habits
│   ├─> Evening: Update logs
│   └─> Real-time streak calculation
│
├─ VIEW DASHBOARD (anytime)
│   ├─> See today's progress
│   ├─> Get monthly overview
│   └─> View top 10 habits
│
└─ VIEW ANALYTICS (monthly)
    ├─> Select month/year
    ├─> See completion %
    ├─> View streaks
    └─> See charts
```

---

## 🎯 API RESPONSE EXAMPLES

### Login Success
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "john_doe",
  "token": "1"
}
```

### Get Habits
```json
[
  {
    "id": 1,
    "name": "Exercise",
    "description": "30 min workout",
    "type": "daily",
    "color": "#3498db",
    "category": "Health",
    "created_at": "2026-03-17T10:00:00"
  },
  ...
]
```

### Create Log
```json
{
  "id": 1,
  "habit_id": 1,
  "date": "2026-03-17",
  "completed": true,
  "notes": ""
}
```

### Analytics Response
```json
{
  "month": "3",
  "year": "2026",
  "overall_percentage": 81.33,
  "habits": [
    {
      "habit_id": 1,
      "name": "Exercise",
      "color": "#3498db",
      "percentage": 90.5,
      "completed": 28,
      "total": 31
    },
    ...
  ]
}
```

---

## 🔌 INTEGRATION POINTS

```
┌─────────────────────────────────────────────────────┐
│              FRONTEND (React)                        │
│  ├─ Components                                      │
│  ├─ State Management (useState)                     │
│  └─ HTTP Client (Axios)                             │
└──────────────────┬──────────────────────────────────┘
                   │
         ┌─────────┴────────┐
         │ REST API Calls   │
         └─────────┬────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│              BACKEND (Flask)                         │
│  ├─ API Routes (@app.route)                        │
│  ├─ Business Logic                                  │
│  ├─ Error Handling                                  │
│  └─ Database Queries (SQLAlchemy)                   │
└──────────────────┬──────────────────────────────────┘
                   │
         ┌─────────┴────────┐
         │ SQL Queries      │
         └─────────┬────────┘
                   │
┌──────────────────▼──────────────────────────────────┐
│          DATABASE (PostgreSQL)                       │
│  ├─ Tables                                          │
│  ├─ Indexes                                         │
│  ├─ Constraints                                     │
│  └─ Data Persistence                                │
└──────────────────────────────────────────────────────┘
```

---

## 📈 SCALING CONSIDERATIONS (Future)

```
Current Setup (Single Machine):
Frontend → Backend → Database
(All on localhost)

        ▼ GROWTH ▼

Separate Servers:
Frontend Server (Vercel)
Backend Server (Heroku)
Database Server (AWS RDS)

        ▼ GROWTH ▼

Advanced Setup:
- Load Balancer
- Multiple Backend Servers
- Redis Cache
- CDN for Frontend
- Database Replication
- Message Queue (Celery)
```

---

## 🔍 DEBUG TOOLS & PORTS

```
Tool                  Port      URL
─────────────────────────────────────────────
React Dev Server      3000      http://localhost:3000
Flask API             5000      http://localhost:5000
PostgreSQL            5432      localhost:5432
pgAdmin (optional)    5050      http://localhost:5050
```

---

## ✨ SYSTEM REQUIREMENTS

```
Component         Requirement          Current Setup
─────────────────────────────────────────────────
Python            3.8+                 ✅ Windows
Node.js           14+                  ✅ Windows
PostgreSQL        12+                  ✅ Windows (local)
RAM               2GB+                 ✅ Adequate
Storage           500MB+               ✅ Sufficient
Network           Internet             ✅ For npm/pip
```

---

## 🚀 DEPLOYMENT ARCHITECTURE (Recommended)

```
                    User's Browser
                           │
                    ┌───────▼────────┐
                    │  CDN / Cache   │
                    │  (Cloudflare)  │
                    └───────┬────────┘
                            │
                    ┌───────▼────────┐
                    │ Frontend Repo  │
                    │ (Vercel/Git)   │
                    └───────┬────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
    ┌───▼───┐          ┌───▼───┐          ┌───▼───┐
    │ API 1 │          │ API 2 │          │ API 3 │
    │(Node) │          │(Node) │          │(Node) │
    └───┬───┘          └───┬───┘          └───┬───┘
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
                    ┌──────▼──────┐
                    │  Load Bal.  │
                    └──────┬──────┘
                           │
            ┌──────────────┼──────────────┐
            │              │              │
        ┌───▼──┐       ┌───▼──┐      ┌───▼──┐
        │Flask │       │Flask │      │Flask │
        │ API  │       │ API  │      │ API  │
        └───┬──┘       └───┬──┘      └───┬──┘
            │              │             │
            └──────────────┼─────────────┘
                           │
                    ┌──────▼──────┐
                    │  AWS RDS    │
                    │ PostgreSQL  │
                    └─────────────┘
```

---

This is the complete system! Every user action flows through this architecture.
