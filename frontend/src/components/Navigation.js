import React from 'react';
import { Link, useLocation } from 'react-router-dom';

function Navigation({ onLogout }) {
  const location = useLocation();

  const isActive = (path) => {
    return location.pathname === path ? 'active' : '';
  };

  return (
    <nav>
      <div className="logo">📊 Habit Tracker</div>
      <ul>
        <li>
          <Link to="/dashboard" className={isActive('/dashboard')}>
            Dashboard
          </Link>
        </li>
        <li>
          <Link to="/habits" className={isActive('/habits')}>
            Habits
          </Link>
        </li>
        <li>
          <Link to="/analytics" className={isActive('/analytics')}>
            Analytics
          </Link>
        </li>
      </ul>
      <button className="logout-btn" onClick={onLogout}>
        Logout
      </button>
    </nav>
  );
}

export default Navigation;
