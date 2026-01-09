import { useState, useEffect } from 'react'
import axios from 'axios'
import { Trash2, Plus, CheckCircle2, Circle, Loader2 } from 'lucide-react'

function App() {
  const [tasks, setTasks] = useState([])
  const [newTitle, setNewTitle] = useState("")
  const [loading, setLoading] = useState(true)

  // 1. Fetch all tasks from your FastAPI Backend
  const fetchTasks = async () => {
    try {
      // We use the direct IP to avoid potential localhost resolution delays
      const res = await axios.get("http://127.0.0.1:8000/tasks/")
      setTasks(res.data)
      setLoading(false)
    } catch (err) {
      console.error("Backend Connection Error:", err)
      setLoading(false)
    }
  }

  // Load tasks automatically when the page opens
  useEffect(() => {
    fetchTasks()
  }, [])

  // 2. Add a new task to Neon Database
  const addTask = async () => {
    if (!newTitle.trim()) return
    try {
      await axios.post("http://127.0.0.1:8000/tasks/", { 
        title: newTitle, 
        is_completed: false 
      })
      setNewTitle("") // Clear input
      fetchTasks()    // Refresh list
    } catch (err) {
      alert("Make sure your Backend is running on Port 8000!")
    }
  }

  // 3. Toggle Task Completion (Cross out)
  const toggleTask = async (task) => {
    try {
      await axios.put(`http://127.0.0.1:8000/tasks/${task.id}`, {
        ...task,
        is_completed: !task.is_completed
      })
      fetchTasks()
    } catch (err) {
      console.error("Update failed:", err)
    }
  }

  // 4. Delete Task from Neon
  const deleteTask = async (id) => {
    try {
      await axios.delete(`http://127.0.0.1:8000/tasks/${id}`)
      fetchTasks()
    } catch (err) {
      console.error("Delete failed:", err)
    }
  }

  return (
    <div style={{ 
      minHeight: '100vh', 
      backgroundColor: '#f4f7f6', 
      padding: '40px 20px', 
      fontFamily: 'system-ui, sans-serif' 
    }}>
      <div style={{ 
        maxWidth: '500px', 
        margin: '0 auto', 
        backgroundColor: '#fff', 
        padding: '30px', 
        borderRadius: '12px', 
        boxShadow: '0 4px 6px rgba(0,0,0,0.1)' 
      }}>
        <h1 style={{ color: '#333', marginBottom: '20px', textAlign: 'center' }}>Hackathon Todo</h1>

        {/* Input Section */}
        <div style={{ display: 'flex', gap: '10px', marginBottom: '30px' }}>
          <input 
            type="text"
            value={newTitle} 
            onChange={(e) => setNewTitle(e.target.value)}
            placeholder="What's the next goal?"
            style={{ 
              flex: 1, 
              padding: '12px', 
              borderRadius: '6px', 
              border: '1px solid #ddd',
              fontSize: '16px'
            }}
            onKeyPress={(e) => e.key === 'Enter' && addTask()}
          />
          <button 
            onClick={addTask} 
            style={{ 
              padding: '10px 20px', 
              backgroundColor: '#2563eb', 
              color: 'white', 
              border: 'none', 
              borderRadius: '6px', 
              cursor: 'pointer',
              display: 'flex',
              alignItems: 'center'
            }}
          >
            <Plus size={20} />
          </button>
        </div>

        {/* Task List Section */}
        {loading ? (
          <div style={{ textAlign: 'center', color: '#666' }}>
            <Loader2 style={{ animation: 'spin 1s linear infinite' }} />
            <p>Connecting to Neon...</p>
          </div>
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {tasks.map(task => (
              <div 
                key={task.id} 
                style={{ 
                  display: 'flex', 
                  alignItems: 'center', 
                  justifyContent: 'space-between', 
                  padding: '12px', 
                  backgroundColor: '#fff', 
                  border: '1px solid #edf2f7',
                  borderRadius: '8px'
                }}
              >
                <div 
                  onClick={() => toggleTask(task)}
                  style={{ display: 'flex', alignItems: 'center', gap: '12px', cursor: 'pointer', flex: 1 }}
                >
                  {task.is_completed ? (
                    <CheckCircle2 color="#10b981" />
                  ) : (
                    <Circle color="#cbd5e1" />
                  )}
                  <span style={{ 
                    color: task.is_completed ? '#94a3b8' : '#1e293b',
                    textDecoration: task.is_completed ? 'line-through' : 'none'
                  }}>
                    {task.title}
                  </span>
                </div>
                
                <button 
                  onClick={() => deleteTask(task.id)}
                  style={{ 
                    background: 'none', 
                    border: 'none', 
                    color: '#ef4444', 
                    cursor: 'pointer',
                    padding: '5px'
                  }}
                >
                  <Trash2 size={18} />
                </button>
              </div>
            ))}
            {tasks.length === 0 && (
              <p style={{ textAlign: 'center', color: '#94a3b8' }}>No tasks in Neon. Add your first goal!</p>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App