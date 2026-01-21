import React from 'react';
import { useNavigate } from 'react-router-dom';

export default function RoleSelect() {
  const navigate = useNavigate();

  const handleRoleSelect = (role) => {
    if (role === 'student') navigate('/signup/student');
    else if (role === 'instructor') navigate('/signup/instructor');
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Sign Up as</h2>
      <div style={styles.buttonGroup}>
        <button style={styles.button} onClick={() => handleRoleSelect('student')}>
          Student
        </button>
        <button style={styles.button} onClick={() => handleRoleSelect('instructor')}>
          Instructor
        </button>
      </div>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: '400px',
    margin: '100px auto',
    padding: '30px',
    border: '1px solid #ddd',
    borderRadius: '10px',
    textAlign: 'center',
    backgroundColor: 'white',
    boxShadow: '0 2px 10px rgba(0,0,0,0.1)',
  },
  title: { marginBottom: '30px', color: '#2c3e50' },
  buttonGroup: { display: 'flex', justifyContent: 'space-around' },
  button: {
    padding: '15px 30px',
    fontSize: '16px',
    borderRadius: '5px',
    border: 'none',
    cursor: 'pointer',
    backgroundColor: '#3498db',
    color: 'white',
    fontWeight: 'bold',
  },
};
