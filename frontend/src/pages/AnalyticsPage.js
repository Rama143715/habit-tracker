import React, { useState, useEffect } from 'react';
import axios from 'axios';
import {
  LineChart, Line, BarChart, Bar, PieChart, Pie, Cell,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';
import { format } from 'date-fns';

const API_BASE = 'http://localhost:5000/api';

function AnalyticsPage({ user }) {
  const [habits, setHabits] = useState([]);
  const [selectedHabit, setSelectedHabit] = useState(null);
  const [selectedMonth, setSelectedMonth] = useState(new Date().getMonth() + 1);
  const [selectedYear, setSelectedYear] = useState(new Date().getFullYear());
  const [monthlyStats, setMonthlyStats] = useState(null);
  const [habitAnalytics, setHabitAnalytics] = useState(null);
  const [weeklyData, setWeeklyData] = useState(null);
  const [loading, setLoading] = useState(true);

  const months = ['January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'];

  useEffect(() => {
    fetchHabits();
  }, [user?.id]);

  useEffect(() => {
    fetchMonthlyStats();
  }, [selectedMonth, selectedYear]);

  useEffect(() => {
    if (selectedHabit) {
      fetchHabitAnalytics();
      fetchWeeklyData();
    }
  }, [selectedHabit]);

  const fetchHabits = async () => {
    try {
      const response = await axios.get(`${API_BASE}/habits?user_id=${user.id}`);
      setHabits(response.data);
      if (response.data.length > 0) {
        setSelectedHabit(response.data[0].id);
      }
    } catch (error) {
      console.error('Error fetching habits:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchMonthlyStats = async () => {
    try {
      const response = await axios.get(
        `${API_BASE}/analytics/monthly?user_id=${user.id}&month=${selectedMonth}&year=${selectedYear}`
      );
      setMonthlyStats(response.data);
    } catch (error) {
      console.error('Error fetching monthly stats:', error);
    }
  };

  const fetchHabitAnalytics = async () => {
    try {
      const response = await axios.get(
        `${API_BASE}/analytics/habit/${selectedHabit}?month=${selectedMonth}&year=${selectedYear}`
      );
      setHabitAnalytics(response.data);
    } catch (error) {
      console.error('Error fetching habit analytics:', error);
    }
  };

  const fetchWeeklyData = async () => {
    try {
      const response = await axios.get(
        `${API_BASE}/analytics/weekly?habit_id=${selectedHabit}`
      );
      const data = Object.entries(response.data).map(([week, data]) => ({
        week: `Week ${week}`,
        completed: data.completed,
        incomplete: data.total - data.completed,
        percentage: ((data.completed / data.total) * 100).toFixed(1)
      }));
      setWeeklyData(data);
    } catch (error) {
      console.error('Error fetching weekly data:', error);
    }
  };

  const COLORS = ['#2ecc71', '#e74c3c'];

  if (loading) {
    return <div className="loading">Loading analytics...</div>;
  }

  return (
    <div className="container">
      <h1 className="page-title">📈 Analytics & Statistics</h1>

      {/* Month/Year Selection */}
      <div className="card" style={{ marginBottom: '2rem' }}>
        <h2 style={{ marginBottom: '1rem' }}>Select Period</h2>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
          <div className="form-group">
            <label>Month</label>
            <select
              value={selectedMonth}
              onChange={(e) => setSelectedMonth(parseInt(e.target.value))}
            >
              {months.map((month, idx) => (
                <option key={idx} value={idx + 1}>{month}</option>
              ))}
            </select>
          </div>
          <div className="form-group">
            <label>Year</label>
            <select
              value={selectedYear}
              onChange={(e) => setSelectedYear(parseInt(e.target.value))}
            >
              {[2023, 2024, 2025, 2026].map(year => (
                <option key={year} value={year}>{year}</option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* Monthly Overview */}
      {monthlyStats && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h2 style={{ marginBottom: '1.5rem' }}>
            {months[selectedMonth - 1]} {selectedYear} - Overall Progress
          </h2>

          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
            gap: '1rem',
            marginBottom: '2rem'
          }}>
            <div className="stat-box">
              <div className="stat-label">Completion Rate</div>
              <div className="stat-value">{monthlyStats.overall_percentage.toFixed(1)}%</div>
            </div>
          </div>

          {monthlyStats.habits.length > 0 && (
            <>
              <h3 style={{ marginBottom: '1rem' }}>Top 10 Habits</h3>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={monthlyStats.habits}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" angle={-45} textAnchor="end" height={80} />
                  <YAxis />
                  <Tooltip />
                  <Bar dataKey="percentage" fill="#3498db" />
                </BarChart>
              </ResponsiveContainer>

              <table style={{ marginTop: '2rem' }}>
                <thead>
                  <tr>
                    <th>Habit</th>
                    <th>Completion %</th>
                    <th>Completed</th>
                  </tr>
                </thead>
                <tbody>
                  {monthlyStats.habits.slice(0, 10).map(habit => (
                    <tr key={habit.habit_id}>
                      <td style={{ color: habit.color, fontWeight: 'bold', fontSize: '0.9rem' }}>
                        ● {habit.name}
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
            </>
          )}
        </div>
      )}

      {/* Individual Habit Analytics */}
      {habits.length > 0 && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h2 style={{ marginBottom: '1rem' }}>Habit Details</h2>

          <div className="form-group" style={{ marginBottom: '1.5rem' }}>
            <label htmlFor="habit-select">Select Habit</label>
            <select
              id="habit-select"
              value={selectedHabit}
              onChange={(e) => setSelectedHabit(parseInt(e.target.value))}
            >
              {habits.map(habit => (
                <option key={habit.id} value={habit.id}>
                  {habit.name}
                </option>
              ))}
            </select>
          </div>

          {habitAnalytics && (
            <>
              <div style={{
                display: 'grid',
                gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))',
                gap: '1rem',
                marginBottom: '2rem'
              }}>
                <div className="stat-box">
                  <div className="stat-label">Completion %</div>
                  <div className="stat-value">{habitAnalytics.percentage.toFixed(1)}%</div>
                </div>
                <div className="stat-box">
                  <div className="stat-label">Current Streak</div>
                  <div className="stat-value">{habitAnalytics.current_streak}</div>
                </div>
                <div className="stat-box">
                  <div className="stat-label">Longest Streak</div>
                  <div className="stat-value">{habitAnalytics.longest_streak}</div>
                </div>
                <div className="stat-box">
                  <div className="stat-label">Times Completed</div>
                  <div className="stat-value">{habitAnalytics.completed}/{habitAnalytics.total_logs}</div>
                </div>
              </div>

              {/* Pie Chart */}
              <div style={{ marginBottom: '2rem' }}>
                <h3 style={{ marginBottom: '1rem' }}>Completion Distribution</h3>
                <ResponsiveContainer width="100%" height={250}>
                  <PieChart>
                    <Pie
                      data={[
                        { name: 'Completed', value: habitAnalytics.completed },
                        { name: 'Missed', value: habitAnalytics.total_logs - habitAnalytics.completed }
                      ]}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, value, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {COLORS.map((color, index) => (
                        <Cell key={`cell-${index}`} fill={color} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </div>

              {/* Weekly Data */}
              {weeklyData && weeklyData.length > 0 && (
                <div>
                  <h3 style={{ marginBottom: '1rem' }}>Weekly Breakdown</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <BarChart data={weeklyData}>
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis dataKey="week" />
                      <YAxis />
                      <Tooltip />
                      <Legend />
                      <Bar dataKey="completed" fill="#2ecc71" name="Completed" />
                      <Bar dataKey="incomplete" fill="#e74c3c" name="Missed" />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              )}
            </>
          )}
        </div>
      )}

      {habits.length === 0 && (
        <div className="alert alert-info">
          📝 No habits to analyze. <a href="/habits">Create some habits first!</a>
        </div>
      )}
    </div>
  );
}

export default AnalyticsPage;
