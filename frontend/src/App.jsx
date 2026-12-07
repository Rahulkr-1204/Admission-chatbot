
import { useState, useRef, useEffect } from 'react'
import { Send, RefreshCw, Minus, Bot } from 'lucide-react'
import './App.css'
import AdminUpload from './AdminUpload'

function App() {
  const initialMessage = {
    role: 'assistant',
    text: "Hi! I'm Niaa 👋 Welcome! I'm here to help you with admissions, courses, fees, and anything you'd like to know about our institute."
  }

  const [messages, setMessages] = useState([initialMessage])
  const [input, setInput] = useState('')
  const [isTyping, setIsTyping] = useState(false)
  const [showAdmin, setShowAdmin] = useState(false)

  const chatBodyRef = useRef(null)

  const suggestions = [
    'What courses do you offer?',
    'Tell me about admission',
    'What are the fees?'
  ]

  // Send message to Flask backend
  const handleSend = async (messageText = input) => {
    const text = messageText.trim()

    if (!text || isTyping) return

    setMessages(prev => [
      ...prev,
      {
        role: 'user',
        text
      }
    ])

    setInput('')
    setIsTyping(true)

    try {
      const response = await fetch(
        'http://127.0.0.1:5000/api/chat',
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            message: text
          })
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.error || 'Something went wrong')
      }

      setMessages(prev => [
        ...prev,
        {
          role: 'assistant',
          text: data.reply
        }
      ])

    } catch (error) {
      console.error('Chat API Error:', error)

      setMessages(prev => [
        ...prev,
        {
          role: 'assistant',
          text: 'Sorry, I am unable to connect right now. Please try again.'
        }
      ])

    } finally {
      setIsTyping(false)
    }
  }

  // Handle quick suggestions
  const handleSuggestion = (text) => {
    handleSend(text)
  }

  // Reset chat
  const handleReset = () => {
    setMessages([initialMessage])
    setInput('')
    setIsTyping(false)
  }

  // Auto-scroll to latest message
  useEffect(() => {
    if (chatBodyRef.current) {
      chatBodyRef.current.scrollTop =
        chatBodyRef.current.scrollHeight
    }
  }, [messages, isTyping])

  return (
    <div className="chatbot-container">

      {/* Header */}
      <header className="chat-header">
        <div className="bot-profile">
          <div className="bot-avatar">
            <Bot size={24} />
          </div>

          <div className="bot-info">
            <h2>Niaa</h2>
            <span className="online-status">
              Online · Admission Assistant
            </span>
          </div>
        </div>

        {/* Header Actions */}
        <div className="header-actions">

          {/* Admin Upload Toggle */}
          <button
            onClick={() => setShowAdmin(prev => !prev)}
            title="Admin Upload"
          >
            {showAdmin ? 'Back to Chat' : 'Admin Upload'}
          </button>

          {/* Reset Chat */}
          <button onClick={handleReset} title="Refresh chat">
            <RefreshCw size={18} />
          </button>

          {/* Minimize */}
          <button title="Minimize">
            <Minus size={18} />
          </button>

        </div>
      </header>

      {/* Admin Upload Panel */}
      {showAdmin && <AdminUpload />}

      {/* Messages */}
      <main className="chat-body" ref={chatBodyRef}>

        <div className="welcome-date">
          TODAY
        </div>

        {messages.map((message, index) => (
          <div
            key={index}
            className={`message-row ${message.role}`}
          >
            {message.role === 'assistant' && (
              <div className="message-avatar">
                <Bot size={16} />
              </div>
            )}

            <div className="message-bubble">
              {message.text}
            </div>
          </div>
        ))}

        {/* Typing Indicator */}
        {isTyping && (
          <div className="message-row assistant">
            <div className="message-avatar">
              <Bot size={16} />
            </div>

            <div className="message-bubble typing-indicator">
              Niaa is typing...
            </div>
          </div>
        )}

        {/* Quick Suggestions */}
        {messages.length === 1 && !isTyping && (
          <div className="suggestions">
            <p>Quick questions</p>

            {suggestions.map((suggestion, index) => (
              <button
                key={index}
                onClick={() => handleSuggestion(suggestion)}
              >
                {suggestion}
              </button>
            ))}
          </div>
        )}

      </main>

      {/* Chat Input */}
      <form
        className="chat-input-area"
        onSubmit={(e) => {
          e.preventDefault()
          handleSend()
        }}
      >
        <input
          type="text"
          placeholder="Type your message..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={isTyping}
        />

        <button
          type="submit"
          disabled={!input.trim() || isTyping}
        >
          <Send size={18} />
        </button>
      </form>

      {/* Footer */}
      <footer className="chat-footer">
        Powered by Niaa AI
      </footer>

    </div>
  )
}

export default App
