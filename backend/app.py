from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime, timedelta

# Initialize Flask app
app = Flask(__name__)
# Use SQLite directly instead of config file
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///habit_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

# Initialize extensions
db = SQLAlchemy(app)

# Configure CORS properly
CORS(app, 
     origins=["http://localhost:3000", "http://localhost:5000"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
     allow_headers=["Content-Type", "Authorization"],
     supports_credentials=True)

# ==================== DATABASE MODELS ====================

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    habits = db.relationship('Habit', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<User {self.username}>'

class Habit(db.Model):
    __tablename__ = 'habits'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, default='')
    type = db.Column(db.String(20), default='daily')
    color = db.Column(db.String(7), default='#3498db')
    category = db.Column(db.String(50), default='General')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    logs = db.relationship('HabitLog', backref='habit', lazy=True, cascade='all, delete-orphan')
    streak = db.relationship('StreakData', backref='habit', uselist=False, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Habit {self.name}>'

class HabitLog(db.Model):
    __tablename__ = 'habit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer, db.ForeignKey('habits.id'), nullable=False)
    date = db.Column(db.Date, nullable=False, index=True)
    completed = db.Column(db.Boolean, default=False)
    notes = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('habit_id', 'date', name='unique_habit_date'),)
    
    def __repr__(self):
        return f'<HabitLog {self.habit_id} - {self.date}>'

class StreakData(db.Model):
    __tablename__ = 'streak_data'
    
    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer, db.ForeignKey('habits.id'), nullable=False, unique=True)
    current_streak = db.Column(db.Integer, default=0)
    longest_streak = db.Column(db.Integer, default=0)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Streak {self.habit_id}: current={self.current_streak}>'

@app.before_request
def handle_preflight():
    if request.method == "OPTIONS":
        response = jsonify({'status': 'ok'})
        response.headers.add("Access-Control-Allow-Origin", "http://localhost:3000")
        response.headers.add("Access-Control-Allow-Headers", "Content-Type,Authorization")
        response.headers.add("Access-Control-Allow-Methods", "GET,PUT,POST,DELETE,OPTIONS")
        return response

# ==================== TEST ENDPOINTS ====================

@app.route('/api/test', methods=['GET', 'POST', 'OPTIONS'])
def test_endpoint():
    """Test endpoint to verify API is working"""
    return jsonify({
        'status': 'ok',
        'message': 'Backend API is working!',
        'timestamp': datetime.utcnow().isoformat()
    }), 200

# ==================== AUTH ROUTES ====================

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password required'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    user = User(
        email=data['email'],
        username=data.get('username', data['email']),
        password_hash=generate_password_hash(data['password'])
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'id': user.id, 'email': user.email, 'username': user.username}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not check_password_hash(user.password_hash, data['password']):
        return jsonify({'error': 'Invalid email or password'}), 401
    
    return jsonify({
        'id': user.id,
        'email': user.email,
        'username': user.username,
        'token': user.id  # In production, use JWT
    }), 200

# ==================== HABIT ROUTES ====================

@app.route('/api/habits', methods=['GET'])
def get_habits():
    user_id = request.args.get('user_id')
    habits = Habit.query.filter_by(user_id=user_id).all()
    
    return jsonify([{
        'id': h.id,
        'name': h.name,
        'description': h.description,
        'type': h.type,
        'color': h.color,
        'category': h.category,
        'created_at': h.created_at.isoformat()
    } for h in habits]), 200

@app.route('/api/habits', methods=['POST'])
def create_habit():
    data = request.get_json()
    
    habit = Habit(
        user_id=data['user_id'],
        name=data['name'],
        description=data.get('description', ''),
        type=data.get('type', 'daily'),
        color=data.get('color', '#3498db'),
        category=data.get('category', 'General')
    )
    
    db.session.add(habit)
    db.session.commit()
    
    return jsonify({
        'id': habit.id,
        'name': habit.name,
        'type': habit.type,
        'color': habit.color
    }), 201

@app.route('/api/habits/<int:habit_id>', methods=['PUT'])
def update_habit(habit_id):
    habit = Habit.query.get(habit_id)
    if not habit:
        return jsonify({'error': 'Habit not found'}), 404
    
    data = request.get_json()
    habit.name = data.get('name', habit.name)
    habit.description = data.get('description', habit.description)
    habit.color = data.get('color', habit.color)
    
    db.session.commit()
    
    return jsonify({'message': 'Habit updated'}), 200

@app.route('/api/habits/<int:habit_id>', methods=['DELETE'])
def delete_habit(habit_id):
    habit = Habit.query.get(habit_id)
    if not habit:
        return jsonify({'error': 'Habit not found'}), 404
    
    db.session.delete(habit)
    db.session.commit()
    
    return jsonify({'message': 'Habit deleted'}), 200

# ==================== LOGGING ROUTES ====================

@app.route('/api/logs', methods=['GET'])
def get_logs():
    from datetime import datetime as dt
    habit_id = request.args.get('habit_id')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = HabitLog.query.filter_by(habit_id=habit_id)
    
    if start_date:
        try:
            start = dt.strptime(start_date, '%Y-%m-%d').date()
            query = query.filter(HabitLog.date >= start)
        except:
            pass
    
    if end_date:
        try:
            end = dt.strptime(end_date, '%Y-%m-%d').date()
            query = query.filter(HabitLog.date <= end)
        except:
            pass
    
    logs = query.all()
    
    return jsonify([{
        'id': l.id,
        'habit_id': l.habit_id,
        'date': l.date.isoformat(),
        'completed': l.completed,
        'notes': l.notes
    } for l in logs]), 200

@app.route('/api/logs', methods=['POST'])
def create_log():
    from datetime import datetime as dt
    data = request.get_json()
    
    # Parse date string to date object
    try:
        log_date = dt.strptime(data['date'], '%Y-%m-%d').date()
    except:
        return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400
    
    # Check if log already exists for this date
    existing = HabitLog.query.filter_by(
        habit_id=data['habit_id'],
        date=log_date
    ).first()
    
    if existing:
        existing.completed = data['completed']
        existing.notes = data.get('notes', '')
        db.session.commit()
        return jsonify({'id': existing.id, 'message': 'Log updated'}), 200
    
    log = HabitLog(
        habit_id=data['habit_id'],
        date=log_date,
        completed=data['completed'],
        notes=data.get('notes', '')
    )
    
    
    db.session.add(log)
    db.session.commit()
    
    # Update streak
    update_streak(data['habit_id'])
    
    return jsonify({'id': log.id}), 201

@app.route('/api/logs/<int:log_id>', methods=['PUT'])
def update_log(log_id):
    log = HabitLog.query.get(log_id)
    if not log:
        return jsonify({'error': 'Log not found'}), 404
    
    data = request.get_json()
    log.completed = data.get('completed', log.completed)
    log.notes = data.get('notes', log.notes)
    
    db.session.commit()
    update_streak(log.habit_id)
    
    return jsonify({'message': 'Log updated'}), 200

# ==================== ANALYTICS ROUTES ====================

@app.route('/api/analytics/habit/<int:habit_id>', methods=['GET'])
def get_habit_analytics(habit_id):
    habit = Habit.query.get(habit_id)
    if not habit:
        return jsonify({'error': 'Habit not found'}), 404
    
    month = request.args.get('month')
    year = request.args.get('year')
    
    logs = HabitLog.query.filter_by(habit_id=habit_id).all()
    
    total = len(logs)
    completed = len([l for l in logs if l.completed])
    percentage = (completed / total * 100) if total > 0 else 0
    
    streak = StreakData.query.filter_by(habit_id=habit_id).first()
    
    return jsonify({
        'habit_id': habit_id,
        'name': habit.name,
        'total_logs': total,
        'completed': completed,
        'percentage': round(percentage, 1),
        'current_streak': streak.current_streak if streak else 0,
        'longest_streak': streak.longest_streak if streak else 0
    }), 200

@app.route('/api/analytics/monthly', methods=['GET'])
def get_monthly_analytics():
    user_id = request.args.get('user_id')
    month = request.args.get('month')
    year = request.args.get('year')
    
    habits = Habit.query.filter_by(user_id=user_id).all()
    
    analytics = []
    total_completed = 0
    total_logs = 0
    
    for habit in habits:
        logs = HabitLog.query.filter_by(habit_id=habit.id).all()
        
        # Filter by month/year if provided
        if month and year:
            logs = [l for l in logs if l.date.month == int(month) and l.date.year == int(year)]
        
        total = len(logs)
        completed = len([l for l in logs if l.completed])
        percentage = (completed / total * 100) if total > 0 else 0
        
        total_logs += total
        total_completed += completed
        
        analytics.append({
            'habit_id': habit.id,
            'name': habit.name,
            'color': habit.color,
            'percentage': round(percentage, 1),
            'completed': completed,
            'total': total
        })
    
    overall_percentage = (total_completed / total_logs * 100) if total_logs > 0 else 0
    
    return jsonify({
        'month': month,
        'year': year,
        'overall_percentage': round(overall_percentage, 1),
        'habits': sorted(analytics, key=lambda x: x['percentage'], reverse=True)[:10]
    }), 200

@app.route('/api/analytics/weekly', methods=['GET'])
def get_weekly_analytics():
    habit_id = request.args.get('habit_id')
    
    logs = HabitLog.query.filter_by(habit_id=habit_id).all()
    
    # Group by week
    weeks = {}
    for log in logs:
        week_num = log.date.isocalendar()[1]
        if week_num not in weeks:
            weeks[week_num] = {'completed': 0, 'total': 0}
        weeks[week_num]['total'] += 1
        if log.completed:
            weeks[week_num]['completed'] += 1
    
    return jsonify(weeks), 200

# ==================== HELPER FUNCTIONS ====================

def update_streak(habit_id):
    """Update current and longest streak for a habit"""
    logs = HabitLog.query.filter_by(habit_id=habit_id).order_by(HabitLog.date).all()
    
    current_streak = 0
    longest_streak = 0
    temp_streak = 0
    
    for log in logs:
        if log.completed:
            temp_streak += 1
            current_streak = temp_streak
            longest_streak = max(longest_streak, temp_streak)
        else:
            temp_streak = 0
    
    streak = StreakData.query.filter_by(habit_id=habit_id).first()
    if not streak:
        streak = StreakData(habit_id=habit_id)
        db.session.add(streak)
    
    streak.current_streak = current_streak
    streak.longest_streak = longest_streak
    
    db.session.commit()

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500

# ==================== DATABASE INITIALIZATION ====================

@app.route('/api/init-db', methods=['POST'])
def init_db():
    """Initialize database - run once on startup"""
    db.create_all()
    return jsonify({'message': 'Database initialized'}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)