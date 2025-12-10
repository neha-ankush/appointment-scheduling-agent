import React, { useState, useRef, useEffect } from 'react'
import axios from 'axios'
import AppointmentConfirmation from './AppointmentConfirmation'

export default function ChatInterface() {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState("")
  const [booking, setBooking] = useState(null)
  const scrollRef = useRef(null)

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight
    }
  }, [messages])

  const sendMessage = async () => {
    if (!input.trim()) return

    const userMsg = { sender: "user", text: input }
    setMessages(prev => [...prev, userMsg])

    try {
      const res = await axios.post("http://localhost:8000/api/chat", {
        message: input
      }, { timeout: 10000 })

      const agentMsg = { sender: "agent", text: res.data.reply }
      setMessages(prev => [...prev, agentMsg])

      if (res.data.action && res.data.action.booking) {
        setBooking(res.data.action.booking)
      }
    } catch (err) {
      console.error(err)
      setMessages(prev => [...prev, { sender: "agent", text: "Error contacting backend. Make sure backend is running at http://localhost:8000" }])
    }

    setInput("")
  }

  const onKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <div>
      <div 
        ref={scrollRef}
        style={{ 
          height: 420, 
          overflowY: 'auto',
          padding: 12, 
          border: '1px solid #ccc', 
          borderRadius: 8,
          background: '#fafafa'
        }}>
        {messages.map((m, i) => (
          <div key={i} style={{ 
            textAlign: m.sender === 'user' ? 'right' : 'left',
            margin: '8px 0'
          }}>
            <div style={{
              display: 'inline-block',
              padding: '8px 12px',
              borderRadius: 12,
              maxWidth: '85%',
              whiteSpace: 'pre-wrap',
              background: m.sender === 'user' ? '#d1eaff' : '#eee'
            }}>
              {m.text}
            </div>
          </div>
        ))}
      </div>

      <div style={{ marginTop: 10, display: 'flex', gap: 8 }}>
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={onKeyDown}
          style={{ flex: 1, padding: 10, borderRadius: 6, border: '1px solid #aaa', minHeight: 48 }}
          placeholder="Type your message... (Press Enter to send)"
        />
        <button 
          onClick={sendMessage}
          style={{ padding: '10px 16px', borderRadius: 6, cursor: 'pointer' }}
        >
          Send
        </button>
      </div>

      <AppointmentConfirmation booking={booking} />
    </div>
  )
}
