import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function InstructorSignup() {
  const navigate = useNavigate();
  const { login } = useAuth();

  const [formData, setFormData] = useState({
    first_name: '',
    last_name: '',
    email: '',
    password: '',
    department: '',
    role: 'instructor',
  });
  const [message, setMessage] = useState('');

  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setMessage('');

    try {
      const response = await fetch('http://localhost:8000/api/auth/signup/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData),
      });
      const data = await response.json();

      if (response.status === 201) {
        login(data.user, data.access);
        navigate('/instructor/dashboard');
      } else {
        setMessage(data.message || JSON.stringify(data));
      }
    } catch (error) {
      console.error(error);
      setMessage('Server error. Try again.');
    }
  };

  return (
    <div style={styles.container}>
      <h2>Instructor Signup</h2>
      <form onSubmit={handleSubmit} style={styles.form}>
        <input type="text" name="first_name" placeholder="First Name" value={formData.first_name} onChange={handleChange} required style={styles.input}/>
        <input type="text" name="last_name" placeholder="Last Name" value={formData.last_name} onChange={handleChange} required style={styles.input}/>
        <input type="email" name="email" placeholder="Email" value={formData.email} onChange={handleChange} required style={styles.input}/>
        <input type="password" name="password" placeholder="Password" value={formData.password} onChange={handleChange} required style={styles.input}/>
        <input type="text" name="department" placeholder="Department" value={formData.department} onChange={handleChange} required style={styles.input}/>
        <button type="submit" style={styles.button}>Sign Up</button>
      </form>
      {message && <div style={styles.messageBox}>{message}</div>}
      <p style={styles.loginText}>
        Already have an account? <span style={styles.loginLink} onClick={() => navigate('/login')}>Login</span>
      </p>
    </div>
  );
}

const styles = {
  container: { maxWidth: '400px', margin: '50px auto', padding: '30px', border: '1px solid #ddd', borderRadius: '10px', backgroundColor: 'white', boxShadow: '0 2px 10px rgba(0,0,0,0.1)' },
  form: { display: 'flex', flexDirection: 'column' },
  input: { marginBottom: '15px', padding: '10px', fontSize: '16px', borderRadius: '5px', border: '1px solid #ccc' },
  button: { padding: '12px', fontSize: '16px', borderRadius: '5px', border: 'none', backgroundColor: '#2ecc71', color: 'white', cursor: 'pointer', fontWeight: 'bold' },
  messageBox: { marginTop: '15px', padding: '10px', textAlign: 'center', borderRadius: '5px', border: '1px solid #ccc' },
  loginText: { textAlign: 'center', marginTop: '15px', color: '#555' },
  loginLink: { color: '#3498db', cursor: 'pointer', fontWeight: 'bold' },
};
