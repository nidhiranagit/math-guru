import { useState, useEffect, useMemo } from 'react'
import { useParams, Link } from 'react-router-dom'
import { fetchConcept, enhanceConcept } from '../api'
import katex from 'katex'
import 'katex/dist/katex.min.css'

/* ── Section styling config ── */
const SECTION_STYLES = {
  'DEFINITION':              { icon: '📖', cls: 'sec-definition' },
  'INTUITION':               { icon: '💡', cls: 'sec-intuition' },
  'REASONING':               { icon: '🔍', cls: 'sec-reasoning' },
  'DATA SCIENCE CONNECTION': { icon: '🔗', cls: 'sec-ds' },
  'KEY POINTS':              { icon: '⭐', cls: 'sec-keypoints' },
  'WHY IT MATTERS':          { icon: '🎯', cls: 'sec-why' },
  'APPLICATIONS':            { icon: '⚙️', cls: 'sec-apps' },
  'SUMMARY':                 { icon: '📋', cls: 'sec-summary' },
  'NOTE':                    { icon: '📌', cls: 'sec-note' },
}

/* ── Text math → LaTeX converter ── */
function textToLatex(text) {
  let s = text

  // Superscripts with parens: ^(expr) → ^{expr}
  s = s.replace(/\^(\([^)]+\))/g, (_, p) => `^{${p.slice(1, -1)}}`)

  // sqrt
  s = s.replace(/sqrt\(([^)]+)\)/g, '\\sqrt{$1}')

  // Infinity (before Greek)
  s = s.replace(/\{inf\}/g, '{\\infty}')
  s = s.replace(/(?<![a-zA-Z])inf(?![a-zA-Z])/g, '\\infty ')

  // Integral
  s = s.replace(/(?<![a-zA-Z])int(?=[_^{])/g, '\\int')
  s = s.replace(/(?<![a-zA-Z])int(?=\s|$)/g, '\\int ')

  // Sum, prod
  s = s.replace(/(?<![a-zA-Z])sum(?=[_^{\s]|$)/g, '\\sum')
  s = s.replace(/(?<![a-zA-Z])prod(?=[_^{\s]|$)/g, '\\prod')

  // Nabla, partial
  s = s.replace(/(?<![a-zA-Z\\])nabla(?![a-zA-Z])/g, '\\nabla ')
  s = s.replace(/(?<![a-zA-Z\\])partial(?![a-zA-Z])/g, '\\partial ')

  // Built-in LaTeX functions
  const builtins = ['sin','cos','tan','sec','csc','cot','log','ln','det','lim','max','min','exp','sup','ker','dim','deg','arg','gcd']
  for (const fn of builtins) {
    s = s.replace(new RegExp(`(?<![a-zA-Z\\\\])${fn}(?![a-zA-Z])`, 'g'), `\\${fn} `)
  }

  // Custom operators
  const ops = ['rank','trace','tr','div','curl','grad','nullity','adj','sgn','diag','Var','Cov']
  for (const op of ops) {
    s = s.replace(new RegExp(`(?<![a-zA-Z\\\\])${op}(?![a-zA-Z])`, 'g'), `\\operatorname{${op}}`)
  }

  // Greek letters (upper first)
  const upperGreek = ['Gamma','Delta','Theta','Lambda','Sigma','Phi','Psi','Omega','Pi','Xi']
  const lowerGreek = ['alpha','beta','gamma','delta','epsilon','zeta','eta','theta','iota','kappa','lambda','mu','nu','xi','pi','rho','sigma','tau','upsilon','phi','varphi','chi','psi','omega']

  for (const g of upperGreek) {
    s = s.replace(new RegExp(`(?<![a-zA-Z\\\\])${g}(?![a-zA-Z])`, 'g'), `\\${g} `)
  }
  for (const g of lowerGreek) {
    s = s.replace(new RegExp(`(?<![a-zA-Z\\\\])${g}(?![a-zA-Z])`, 'g'), `\\${g} `)
  }

  // d(theta) → d\theta
  s = s.replace(/d\(\\([a-z]+)\s*\)/g, 'd\\$1 ')

  // Set notation
  s = s.replace(/(?<![a-zA-Z\\])not\s+in(?![a-zA-Z])/g, '\\notin ')
  s = s.replace(/(?<![a-zA-Z\\])in(?![a-zA-Z\\t])/g, '\\in ')
  s = s.replace(/(?<![a-zA-Z\\])subset(?![a-zA-Z])/g, '\\subset ')
  s = s.replace(/(?<![a-zA-Z\\])supset(?![a-zA-Z])/g, '\\supset ')
  s = s.replace(/(?<![a-zA-Z\\])union(?![a-zA-Z])/g, '\\cup ')
  s = s.replace(/(?<![a-zA-Z\\])intersect(?![a-zA-Z])/g, '\\cap ')
  s = s.replace(/(?<![a-zA-Z\\])forall(?![a-zA-Z])/g, '\\forall ')
  s = s.replace(/(?<![a-zA-Z\\])exists(?![a-zA-Z])/g, '\\exists ')
  s = s.replace(/(?<![a-zA-Z\\])emptyset(?![a-zA-Z])/g, '\\emptyset ')

  // Relations
  s = s.replace(/<=/g, '\\leq ')
  s = s.replace(/>=/g, '\\geq ')
  s = s.replace(/!=/g, '\\neq ')
  s = s.replace(/(?<![a-zA-Z\\])approx(?![a-zA-Z])/g, '\\approx ')

  // Logic connectives
  s = s.replace(/(?<![a-zA-Z\\])implies(?![a-zA-Z])/g, '\\Rightarrow ')
  s = s.replace(/(?<![a-zA-Z\\])and(?![a-zA-Z])/g, '\\text{ and } ')
  s = s.replace(/(?<![a-zA-Z\\])or(?![a-zA-Z])/g, '\\text{ or } ')

  // Arrows
  s = s.replace(/->/g, '\\to ')

  // Multiplication dot
  s = s.replace(/\s\*\s/g, ' \\cdot ')

  // Ellipsis
  s = s.replace(/\.\.\./g, '\\ldots ')

  // Cleanup
  s = s.replace(/\s{2,}/g, ' ')
  return s.trim()
}

/* ── KaTeX rendering ── */
function renderKatex(text, displayMode = true) {
  try {
    const latex = textToLatex(text)
    return katex.renderToString(latex, { displayMode, throwOnError: false, strict: false })
  } catch { return null }
}

function MathFormula({ text, display = true }) {
  const html = useMemo(() => renderKatex(text, display), [text, display])
  if (!html) return <span className="math-fallback">{text}</span>
  return <span className="math-rendered" dangerouslySetInnerHTML={{ __html: html }} />
}

/* ── Section header detection ── */
function detectHeader(line) {
  const clean = line.replace(/\*\*/g, '').trim()
  const m = clean.match(/^([A-Z][A-Z\s&\-\/()]{2,}):/)
  if (m) return m[1].trim()
  const md = clean.match(/^#{1,3}\s+([A-Z][A-Z\s&\-\/()]{2,})/)
  if (md) return md[1].trim()
  return null
}

/* ── Parse explanation into sections ── */
function parseSections(text) {
  let cleaned = text.replace(/```[a-z]*\n?/g, '').replace(/```/g, '')
  const lines = cleaned.split('\n')
  const sections = []
  let current = null
  let skip = false

  for (const raw of lines) {
    const line = raw.trim()
    const header = line ? detectHeader(line) : null

    if (header) {
      skip = ['FORMULAS', 'EXAMPLES', 'KEY FORMULAS', 'ORIGINAL FORMULAS', 'ORIGINAL EXAMPLES'].includes(header)
      if (!skip) {
        const colonPos = line.indexOf(':')
        const rest = line.replace(/\*\*/g, '').slice(colonPos + 1).trim()
        current = { header, lines: rest ? [rest] : [] }
        sections.push(current)
      }
    } else if (line && !skip) {
      if (current) {
        current.lines.push(line.replace(/\*\*/g, ''))
      } else {
        current = { header: null, lines: [line.replace(/\*\*/g, '')] }
        sections.push(current)
      }
    }
  }

  return sections
    .map(s => ({ header: s.header, content: s.lines.join('\n').trim() }))
    .filter(s => s.content)
}

/* ── Render section body ── */
function SectionContent({ content }) {
  const lines = content.split('\n').filter(Boolean)
  return (
    <div className="section-body">
      {lines.map((line, i) => {
        const t = line.trim()
        if (/^\(?[0-9]+[\.\)]\s/.test(t)) {
          return <p key={i} className="point-item">{t.replace(/^\(?[0-9]+[\.\)]\s*/, '')}</p>
        }
        if (/^[-•–]\s/.test(t)) {
          return <p key={i} className="bullet-point">{t.replace(/^[-•–]\s*/, '')}</p>
        }
        return <p key={i} className="section-para">{t}</p>
      })}
    </div>
  )
}

/* ── Section card ── */
function SectionCard({ header, content }) {
  const style = SECTION_STYLES[header] || { icon: '📄', cls: 'sec-default' }
  if (!header) {
    return <div className="concept-text-block"><SectionContent content={content} /></div>
  }
  return (
    <div className={`section-card ${style.cls}`}>
      <div className="section-header">
        <span className="section-icon">{style.icon}</span>
        <span className="section-label">{header}</span>
      </div>
      <SectionContent content={content} />
    </div>
  )
}

/* ── Helpers for formula rendering ── */
const MATH_TERMS = new Set(['rank','trace','curl','grad','div','nullity','adj','diag','sin','cos','tan','log','ln','det','lim','max','min','exp','sum','sqrt','mod','dim','deg','ker','sup','arg','gcd','iff','dA','dV','int','prod','implies','and','not','for','all','each',
  'alpha','beta','gamma','delta','epsilon','zeta','eta','theta','iota','kappa','lambda','mu','nu','xi','pi','rho','sigma','tau','upsilon','phi','varphi','chi','psi','omega',
  'Gamma','Delta','Theta','Lambda','Sigma','Phi','Psi','Omega','Pi','Xi',
  'nabla','partial','infty','infinity','subset','supset','union','intersect','forall','exists','emptyset'])

function hasTextWords(text, threshold = 2) {
  const words = (text.match(/\b[a-zA-Z]{3,}\b/g) || [])
  return words.filter(w => !MATH_TERMS.has(w.toLowerCase())).length > threshold
}

/* ── Formula card ── */
function FormulaCard({ formula }) {
  const colonIdx = formula.indexOf(':')
  let label = null
  let expr = formula

  if (colonIdx > 0 && colonIdx < 80) {
    label = formula.slice(0, colonIdx).trim()
    expr = formula.slice(colonIdx + 1).trim()
  }

  // Try splitting at connector words (where, iff, etc.)
  const connectorMatch = expr.match(/^(.+?)\s+(where|iff|if and only if|such that|for all|for each|when)\s+(.+)$/i)

  if (connectorMatch) {
    const mathExpr = connectorMatch[1].trim()
    const connector = connectorMatch[2]
    const rest = connectorMatch[3].trim()
    const useKatex = !hasTextWords(mathExpr, 1)

    return (
      <div className="formula-card">
        {label && <div className="formula-label">{label}</div>}
        <div className="formula-math">
          {useKatex ? <MathFormula text={mathExpr} /> : <span className="formula-text">{mathExpr}</span>}
        </div>
        <div className="formula-where"><em>{connector}</em> {rest}</div>
      </div>
    )
  }

  // Extract trailing text note like "(sign change required)"
  const noteMatch = expr.match(/\s+\(([a-z][a-z\s,]+)\)\s*$/)
  let note = null
  let cleanExpr = expr
  if (noteMatch) {
    note = noteMatch[1]
    cleanExpr = expr.slice(0, -noteMatch[0].length).trim()
  }

  // Fall back to styled text if too many English words
  const useKatex = !hasTextWords(cleanExpr, 1)

  return (
    <div className="formula-card">
      {label && <div className="formula-label">{label}</div>}
      <div className="formula-math">
        {useKatex ? <MathFormula text={cleanExpr} /> : <span className="formula-text">{cleanExpr}</span>}
      </div>
      {note && <div className="formula-note">({note})</div>}
    </div>
  )
}

/* ── Example card ── */
function ExampleCard({ text, index }) {
  return (
    <div className="example-card">
      <div className="example-num">{index + 1}</div>
      <div className="example-text">{text}</div>
    </div>
  )
}

/* ── Main component ── */
export default function Concept() {
  const { chapterId } = useParams()
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [enhanced, setEnhanced] = useState({})
  const [enhancing, setEnhancing] = useState(null)
  const grade = chapterId.split('-')[0]

  useEffect(() => {
    fetchConcept(chapterId).then(d => {
      setData(d)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [chapterId])

  const handleEnhance = async (concept, idx) => {
    if (enhanced[idx]) {
      setEnhanced(prev => { const next = { ...prev }; delete next[idx]; return next })
      return
    }
    setEnhancing(idx)
    try {
      const res = await enhanceConcept({
        chapter_id: chapterId,
        concept_index: idx,
        title: concept.title,
        chapter_title: data.title,
        explanation: concept.explanation,
        formulas: concept.formulas,
        examples: concept.examples,
      })
      setEnhanced(prev => ({ ...prev, [idx]: res.enhanced_explanation }))
    } catch (err) {
      alert('Enhancement failed: ' + err.message)
    } finally {
      setEnhancing(null)
    }
  }

  if (loading) return <div className="loading">Loading...</div>
  if (!data) return <div className="error">Chapter not found</div>

  return (
    <div className="concept-page">
      <div className="page-header">
        <Link to={`/grade/${grade}`} className="back-btn">← Back to Chapters</Link>
        <h1>{data.title}</h1>
        <p>{data.description}</p>
      </div>

      {data.concepts.map((concept, idx) => {
        const sections = parseSections(enhanced[idx] || concept.explanation)
        return (
          <div key={idx} className="concept-section">
            <div className="concept-header-row">
              <h2 className="concept-title">{concept.title}</h2>
              <button
                className={`btn-enhance ${enhanced[idx] ? 'active' : ''}`}
                onClick={() => handleEnhance(concept, idx)}
                disabled={enhancing === idx}
              >
                {enhancing === idx ? 'Loading...' : enhanced[idx] ? 'Show Original' : 'Hinglish + DS Mode'}
              </button>
            </div>

            <div className="concept-body">
              {sections.map((sec, i) => (
                <SectionCard key={i} header={sec.header} content={sec.content} />
              ))}
            </div>

            {concept.formulas.length > 0 && (
              <div className="formulas-section">
                <div className="section-card sec-formulas">
                  <div className="section-header">
                    <span className="section-icon">📐</span>
                    <span className="section-label">KEY FORMULAS</span>
                  </div>
                  <div className="formulas-grid">
                    {concept.formulas.map((f, i) => (
                      <FormulaCard key={i} formula={f} />
                    ))}
                  </div>
                </div>
              </div>
            )}

            {concept.examples.length > 0 && (
              <div className="examples-section">
                <div className="section-card sec-examples">
                  <div className="section-header">
                    <span className="section-icon">📝</span>
                    <span className="section-label">EXAMPLES</span>
                  </div>
                  <div className="examples-list">
                    {concept.examples.map((ex, i) => (
                      <ExampleCard key={i} text={ex} index={i} />
                    ))}
                  </div>
                </div>
              </div>
            )}
          </div>
        )
      })}

      <div className="concept-footer">
        <Link to={`/quiz/${chapterId}`} className="btn btn-quiz btn-large">
          Take Quiz →
        </Link>
      </div>
    </div>
  )
}
