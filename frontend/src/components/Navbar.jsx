import { Link } from 'react-router-dom'

export default function Navbar() {
  return (
    <nav className="navbar">
      <Link to="/" className="navbar-brand">
        <span className="brand-icon">📐</span>
        <span className="brand-text">Math Guru</span>
      </Link>
      <div className="navbar-subtitle">NCERT Mathematics (Class 6-12)</div>
    </nav>
  )
}
