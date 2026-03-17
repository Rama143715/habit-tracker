import React, { useState, useEffect } from 'react';
import axios from 'axios';

const API_BASE = 'http://localhost:5000/api';

function HabitsPage({ user }) {
  const [habits, setHabits] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [editingId, setEditingId] = useState(null);
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    type: 'daily',
    color: '#3498db',
    category: 'General'
  });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const colors = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6', '#1abc9c', '#e67e22'];

  useEffect(() => {
    fetchHabits();
  }, [user?.id]);

  const fetchHabits = async () => {
    try {
      const response = await axios.get(`${API_BASE}/habits?user_id=${user.id}`);
      setHabits(response.data);
    } catch (error) {
      setError('Error fetching habits');
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    if (!formData.name.trim()) {
      setError('Habit name is required');
      return;
    }

    try {
      if (editingId) {
        await axios.put(`${API_BASE}/habits/${editingId}`, formData);
        setSuccess('Habit updated successfully!');
      } else {
        await axios.post(`${API_BASE}/habits`, {
          ...formData,
          user_id: user.id
        });
        setSuccess('Habit created successfully!');
      }

      resetForm();
      fetchHabits();
    } catch (error) {
      setError(error.response?.data?.error || 'Error saving habit');
    }
  };

  const handleEdit = (habit) => {
    setFormData(habit);
    setEditingId(habit.id);
    setShowForm(true);
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this habit?')) {
      try {
        await axios.delete(`${API_BASE}/habits/${id}`);
        setSuccess('Habit deleted successfully!');
        fetchHabits();
      } catch (error) {
        setError('Error deleting habit');
      }
    }
  };

  const resetForm = () => {
    setFormData({
      name: '',
      description: '',
      type: 'daily',
      color: '#3498db',
      category: 'General'
    });
    setEditingId(null);
    setShowForm(false);
  };

  return (
    <div className="container">
      <h1 className="page-title">🎯 My Habits</h1>

      {error && <div className="alert alert-error">{error}</div>}
      {success && <div className="alert alert-success">{success}</div>}

      {/* Create Habit Button */}
      {!showForm && (
        <button
          className="btn btn-primary"
          onClick={() => setShowForm(true)}
          style={{ marginBottom: '2rem' }}
        >
          + Add New Habit
        </button>
      )}

      {/* Habit Form */}
      {showForm && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h2>{editingId ? 'Edit Habit' : 'Create New Habit'}</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="name">Habit Name *</label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleChange}
                placeholder="e.g., Exercise, Read, Meditate"
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="description">Description</label>
              <textarea
                id="description"
                name="description"
                value={formData.description}
                onChange={handleChange}
                placeholder="Why is this habit important?"
                rows="3"
              />
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
              <div className="form-group">
                <label htmlFor="type">Type</label>
                <select
                  id="type"
                  name="type"
                  value={formData.type}
                  onChange={handleChange}
                >
                  <option value="daily">Daily</option>
                  <option value="weekly">Weekly</option>
                  <option value="monthly">Monthly</option>
                </select>
              </div>

              <div className="form-group">
                <label htmlFor="category">Category</label>
                <input
                  type="text"
                  id="category"
                  name="category"
                  value={formData.category}
                  onChange={handleChange}
                  placeholder="e.g., Health, Productivity"
                />
              </div>
            </div>

            <div className="form-group">
              <label>Color</label>
              <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                {colors.map(color => (
                  <div
                    key={color}
                    onClick={() => setFormData({ ...formData, color })}
                    style={{
                      width: '40px',
                      height: '40px',
                      backgroundColor: color,
                      borderRadius: '50%',
                      cursor: 'pointer',
                      border: formData.color === color ? '3px solid black' : 'none'
                    }}
                  />
                ))}
              </div>
            </div>

            <div style={{ display: 'flex', gap: '1rem' }}>
              <button type="submit" className="btn btn-primary">
                {editingId ? 'Update Habit' : 'Create Habit'}
              </button>
              <button
                type="button"
                className="btn"
                onClick={resetForm}
                style={{ backgroundColor: '#95a5a6', color: 'white' }}
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      )}

      {/* Habits List */}
      <div className="grid">
        {habits.map(habit => (
          <div key={habit.id} className="card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start' }}>
              <div>
                <h3 style={{ color: habit.color, marginBottom: '0.5rem' }}>
                  {habit.name}
                </h3>
                <p style={{ fontSize: '0.85rem', color: '#666' }}>
                  <span style={{
                    display: 'inline-block',
                    backgroundColor: '#ecf0f1',
                    padding: '0.25rem 0.75rem',
                    borderRadius: '20px',
                    marginRight: '0.5rem'
                  }}>
                    {habit.type}
                  </span>
                  <span style={{
                    display: 'inline-block',
                    backgroundColor: '#ecf0f1',
                    padding: '0.25rem 0.75rem',
                    borderRadius: '20px'
                  }}>
                    {habit.category}
                  </span>
                </p>
                {habit.description && (
                  <p style={{ fontSize: '0.9rem', marginTop: '0.5rem', color: '#555' }}>
                    {habit.description}
                  </p>
                )}
              </div>
              <div style={{ display: 'flex', gap: '0.5rem' }}>
                <button
                  className="btn btn-primary btn-sm"
                  onClick={() => handleEdit(habit)}
                >
                  Edit
                </button>
                <button
                  className="btn btn-danger btn-sm"
                  onClick={() => handleDelete(habit.id)}
                >
                  Delete
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>

      {habits.length === 0 && !showForm && (
        <div className="alert alert-info">
          📝 No habits yet. Click "Add New Habit" to get started!
        </div>
      )}
    </div>
  );
}

export default HabitsPage;
