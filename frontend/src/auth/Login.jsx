// src/auth/Login.jsx
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage('');

    try {
      const response = await fetch('http://localhost:8000/api/auth/login/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (data.success) {
        // Save user in context
        login(data.user);

        // Redirect based on role
        if (data.user.role === 'student') {
          navigate('/student/dashboard');
        } else if (data.user.role === 'instructor') {
          navigate('/instructor/dashboard');
        } else {
          navigate('/login'); // fallback
        }
      } else {
        setMessage(`❌ ${data.message || 'Login failed'}`);
      }
    } catch (error) {
      console.error('Login error:', error);
      setMessage('❌ Server error. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleSignupClick = () => {
  navigate('/signup/role'); // Go to Role Selection page
};


  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Login to TalkNest</h2>
      <form onSubmit={handleSubmit} style={styles.form}>
        <div style={styles.inputGroup}>
          <label style={styles.label}>Email:</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            style={styles.input}
            placeholder="student@kln.ac.lk"
            required
          />
        </div>

        <div style={styles.inputGroup}>
          <label style={styles.label}>Password:</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            style={styles.input}
            placeholder="Enter password"
            required
          />
        </div>

        <button type="submit" style={styles.button} disabled={loading}>
          {loading ? 'Logging in...' : 'Login'}
        </button>
      </form>

      <div style={styles.signupSection}>
        <p style={styles.signupText}>
          New to TalkNest?{' '}
          <span style={styles.signupLink} onClick={handleSignupClick}>
            Create an account
          </span>
        </p>
      </div>

      {message && <div style={styles.messageBox}>{message}</div>}
    </div>
  );
}

const styles = {
  container: {
    maxWidth: '400px',
    margin: '50px auto',
    padding: '30px',
    border: '1px solid #ddd',
    borderRadius: '10px',
    boxShadow: '0 2px 10px rgba(0,0,0,0.1)',
    backgroundColor: 'rgba(33, 28, 129, 0.1)',
  },
  title: { textAlign: 'center', color: '#2c3e50', marginBottom: '30px' },
  form: { display: 'flex', flexDirection: 'column' },
  inputGroup: { marginBottom: '20px' },
  label: { display: 'block', marginBottom: '5px', fontWeight: '600', color: '#34495e' },
  input: { width: '100%', padding: '12px', border: '1px solid #bdc3c7', borderRadius: '5px', fontSize: '16px' },
  button: {
    backgroundColor: '#3498db',
    color: 'white',
    padding: '12px 20px',
    border: 'none',
    borderRadius: '5px',
    cursor: 'pointer',
    fontSize: '16px',
    fontWeight: 'bold',
    marginTop: '10px',
    width: '100%',
  },
  signupSection: { marginTop: '20px', textAlign: 'center' },
  signupText: { color: '#666', fontSize: '14px' },
  signupLink: { color: '#2ecc71', fontWeight: 'bold', cursor: 'pointer' },
  messageBox: {
    marginTop: '20px',
    padding: '12px',
    backgroundColor: '#f8d7da',
    color: '#721c24',
    borderRadius: '5px',
    textAlign: 'center',
  },
};

export default Login;
