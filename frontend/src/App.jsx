import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import Chapters from './pages/Chapters'
import Concept from './pages/Concept'
import Quiz from './pages/Quiz'
import Results from './pages/Results'
import Navbar from './components/Navbar'
import './App.css'

function App() {
  return (
    <BrowserRouter>
      <div className="app">
        <Navbar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/grade/:grade" element={<Chapters />} />
            <Route path="/concept/:chapterId" element={<Concept />} />
            <Route path="/quiz/:chapterId" element={<Quiz />} />
            <Route path="/results" element={<Results />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App
