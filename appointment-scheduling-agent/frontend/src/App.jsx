import React from 'react'
import ChatInterface from './components/ChatInterface'

export default function App() {
  return (
    <div style={{ maxWidth: 800, margin: '0 auto', padding: 20 }}>
      <h2>Medical Appointment Scheduling Assistant</h2>
      <ChatInterface />
    </div>
  )
}
