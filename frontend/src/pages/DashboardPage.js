import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { format } from 'date-fns';

const API_BASE = 'http://localhost:5000/api';

function DashboardPage({ user }) {
  const [habits, setHabits] = useState([]);
  const [monthlyStats, setMonthlyStats] = useState(null);
  const [selectedDate, setSelectedDate] = useState(new Date());
  const [loading, setLoading] = useState(true);
  const [logs, setLogs] = useState({});

  useEffect(() => {
    fetchHabits();
    fetchMonthlyStats();
  }, [user?.id]);

  useEffect(() => {
    fetchLogsForDate();
  }, [selectedDate, habits]);

  const fetchHabits = async () => {
    try {
      const response = await axios.get(`${API_BASE}/habits?user_id=${user.id}`);
      setHabits(response.data);
    } catch (error) {
      console.error('Error fetching habits:', error);
    }
  };

  const fetchMonthlyStats = async () => {
    try {
      const month = selectedDate.getMonth() + 1;
      const year = selectedDate.getFullYear();
      const response = await axios.get(
        `${API_BASE}/analytics/monthly?user_id=${user.id}&month=${month}&year=${year}`
      );
      setMonthlyStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchLogsForDate = async () => {
    const dateStr = format(selectedDate, 'yyyy-MM-dd');
    const newLogs = {};

    for (const habit of habits) {
      try {
        const response = await axios.get(
          `${API_BASE}/logs?habit_id=${habit.id}&start_date=${dateStr}&end_date=${dateStr}`
        );
        if (response.data.length > 0) {
          newLogs[habit.id] = response.data[0];
        }
      } catch (error) {
        console.error('Error fetching log:', error);
      }
    }

    setLogs(newLogs);
  };

  const handleLogHabit = async (habitId, completed) => {
    const dateStr = format(selectedDate, 'yyyy-MM-dd');

    try {
      const payload = {
        habit_id: habitId,
        date: dateStr,
        completed: completed,
        notes: ''
      };

      await axios.post(`${API_BASE}/logs`, payload);

      // Update local logs
      setLogs(prev => ({
        ...prev,
        [habitId]: { ...logs[habitId], completed }
      }));

      // Refresh stats
      fetchMonthlyStats();
    } catch (error) {
      console.error('Error logging habit:', error);
    }
  };

  const goToDate = (days) => {
    const newDate = new Date(selectedDate);
    newDate.setDate(newDate.getDate() + days);
    setSelectedDate(newDate);
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  return (
    <div className="container">
      <h1 className="page-title">📊 Dashboard</h1>

      {/* Date Navigation */}
      <div className="card" style={{ marginBottom: '2rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <button className="btn btn-primary btn-sm" onClick={() => goToDate(-1)}>
            ← Previous Day
          </button>
          <h2 style={{ margin: 0, fontSize: '1.25rem' }}>
            {format(selectedDate, 'EEEE, MMMM d, yyyy')}
          </h2>
          <button className="btn btn-primary btn-sm" onClick={() => goToDate(1)}>
            Next Day →
          </button>
        </div>
        <button 
          className="btn btn-secondary btn-sm" 
          onClick={() => setSelectedDate(new Date())}
          style={{ marginTop: '0.5rem', width: '100%' }}
        >
          Today
        </button>
      </div>

      {/* Monthly Stats */}
      {monthlyStats && (
        <div className="stat-box" style={{ marginBottom: '2rem' }}>
          <div className="stat-label">Overall Monthly Progress</div>
          <div className="stat-value">{monthlyStats.overall_percentage.toFixed(1)}%</div>
        </div>
      )}

      {/* Daily Habits */}
      <h2 style={{ marginBottom: '1rem' }}>Daily Habits</h2>
      <div className="grid">
        {habits.filter(h => h.type === 'daily').map(habit => (
          <div key={habit.id} className="card">
            <h3 style={{ color: habit.color, marginBottom: '1rem' }}>
              {habit.name}
            </h3>
            <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '1rem' }}>
              {habit.description}
            </p>
            <div className="checkbox-container">
              <input
                type="checkbox"
                id={`habit-${habit.id}`}
                checked={logs[habit.id]?.completed || false}
                onChange={(e) => handleLogHabit(habit.id, e.target.checked)}
              />
              <label htmlFor={`habit-${habit.id}`}>
                {logs[habit.id]?.completed ? '✓ Completed' : 'Mark as completed'}
              </label>
            </div>
          </div>
        ))}
      </div>

      {habits.filter(h => h.type === 'daily').length === 0 && (
        <div className="alert alert-info">
          📝 No daily habits yet. <a href="/habits">Create your first habit!</a>
        </div>
      )}

      {/* Weekly Habits */}
      <h2 style={{ marginBottom: '1rem', marginTop: '2rem' }}>Weekly Habits</h2>
      <div className="grid">
        {habits.filter(h => h.type === 'weekly').map(habit => (
          <div key={habit.id} className="card">
            <h3 style={{ color: habit.color, marginBottom: '1rem' }}>
              {habit.name}
            </h3>
            <div className="checkbox-container">
              <input
                type="checkbox"
                id={`habit-${habit.id}`}
                checked={logs[habit.id]?.completed || false}
                onChange={(e) => handleLogHabit(habit.id, e.target.checked)}
              />
              <label htmlFor={`habit-${habit.id}`}>
                {logs[habit.id]?.completed ? '✓ Completed' : 'Mark as completed'}
              </label>
            </div>
          </div>
        ))}
      </div>

      {/* Top Habits */}
      {monthlyStats && monthlyStats.habits.length > 0 && (
        <div className="card" style={{ marginTop: '2rem' }}>
          <h2 style={{ marginBottom: '1rem' }}>Top 10 Habits This Month</h2>
          <table>
            <thead>
              <tr>
                <th>Habit</th>
                <th>Progress</th>
                <th>Completion</th>
              </tr>
            </thead>
            <tbody>
              {monthlyStats.habits.map(habit => (
                <tr key={habit.habit_id}>
                  <td style={{ color: habit.color, fontWeight: 'bold' }}>
                    {habit.name}
                  </td>
                  <td>
                    <div className="progress-bar">
                      <div 
                        className="progress-fill"
                        style={{ width: `${habit.percentage}%` }}
                      />
                    </div>
                  </td>
                  <td>{habit.percentage.toFixed(1)}% ({habit.completed}/{habit.total})</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default DashboardPage;
