import React from 'react';
import Login from './components/auth/Login';
import './App.css';

function App() {
  return (
    <div className="App">
      <header style={styles.header}>
        <h1 style={styles.title}> TalkNest</h1>
        <p style={styles.subtitle}>A safe space to speak, share, and grow</p>
      </header>
      <main>
        <Login />
      </main>
      <footer style={styles.footer}>
        <p>Software Development Project | React Frontend + Django Backend</p>
      </footer>
    </div>
  );
}

const styles = {
  header: {
    backgroundColor: '#f6f8f8ff',
    color: 'black',
    padding: '40px 20px',
    textAlign: 'center',
    marginBottom: '40px',
  },
  title: {
    margin: '0',
    fontSize: '3rem',
    fontWeight: 'bold',
  },
  subtitle: {
    margin: '10px 0 0 0',
    fontSize: '1.2rem',
    opacity: '0.9',
  },
  footer: {
    textAlign: 'center',
    padding: '20px',
    marginTop: '50px',
    backgroundColor: '#f8f9fa',
    color: '#6c757d',
    borderTop: '1px solid #dee2e6',
    fontSize: '0.9rem',
  },
};

export default App;