import React, { useState, useEffect } from 'react'
import { useRouter } from 'next/router'

interface Inspection {
  id: string
  property_id: string
  room_id: string
  defects: Array<any>
  livability_score: number
  status: string
  created_at: string
}

export default function Results() {
  const router = useRouter()
  const { id } = router.query
  const [inspection, setInspection] = useState<Inspection | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (id) {
      fetchInspection()
    }
  }, [id])

  const fetchInspection = async () => {
    try {
      const res = await fetch('/api/inspections')
      const data = await res.json()
      const found = data.data?.find((i: Inspection) => i.id === id)
      setInspection(found || null)
    } catch (error) {
      console.error('Failed to fetch inspection:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="min-h-screen flex items-center justify-center">Loading...</div>
  }

  if (!inspection) {
    return <div className="min-h-screen flex items-center justify-center">Inspection not found</div>
  }

  const getStatusClass = (status: string) => {
    if (status === 'Green') return 'status-green'
    if (status === 'Yellow') return 'status-yellow'
    return 'status-red'
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800">
      {/* Navigation */}
      <nav className="bg-black/40 backdrop-blur-md border-b border-white/10">
        <div className="container flex justify-between items-center py-4">
          <h1 className="text-2xl font-bold gradient-text">🛡️ Sentinal AI</h1>
          <button
            onClick={() => router.push('/')}
            className="text-white hover:text-blue-400"
          >
            ← Back
          </button>
        </div>
      </nav>

      {/* Results */}
      <div className="container py-12">
        <h2 className="text-3xl font-bold text-white mb-8">Inspection Results</h2>

        {/* Score Card */}
        <div className={`card mb-8 p-8 text-center ${getStatusClass(inspection.status)}`}>
          <h3 className="text-6xl font-bold mb-2">{inspection.livability_score}</h3>
          <p className="text-xl font-semibold mb-4">Livability Score</p>
          <p className="text-lg">
            {inspection.status === 'Green'
              ? '🟢 Safe to Occupy'
              : inspection.status === 'Yellow'
              ? '🟡 Repairs Needed (30 days)'
              : '🔴 Unsafe - Do Not Enter'}
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Property Info */}
          <div className="card">
            <h3 className="text-xl font-bold mb-4">Property Details</h3>
            <p className="text-gray-600 mb-2">
              <strong>Property ID:</strong> {inspection.property_id}
            </p>
            <p className="text-gray-600 mb-2">
              <strong>Room ID:</strong> {inspection.room_id}
            </p>
            <p className="text-gray-600">
              <strong>Inspected:</strong> {new Date(inspection.created_at).toLocaleString()}
            </p>
          </div>

          {/* Defects */}
          <div className="card">
            <h3 className="text-xl font-bold mb-4">Detected Defects ({inspection.defects.length})</h3>
            {inspection.defects.map((defect, idx) => (
              <div key={idx} className="mb-3 pb-3 border-b last:border-b-0">
                <p className="font-semibold">{defect.type}</p>
                <p className="text-sm text-gray-600">{defect.location}</p>
                <p className="text-sm">
                  Severity: {'🔴'.repeat(defect.severity)}
                </p>
              </div>
            ))}
          </div>
        </div>

        {/* Recommendations */}
        <div className="card mt-8">
          <h3 className="text-xl font-bold mb-4">Recommendations</h3>
          <ul className="space-y-2">
            <li className="flex items-start">
              <span className="mr-3">✓</span>
              <span>Schedule professional assessment with qualified contractor</span>
            </li>
            <li className="flex items-start">
              <span className="mr-3">✓</span>
              <span>Document all findings with photos and measurements</span>
            </li>
            <li className="flex items-start">
              <span className="mr-3">✓</span>
              <span>Obtain quotes from licensed professionals</span>
            </li>
            <li className="flex items-start">
              <span className="mr-3">✓</span>
              <span>Keep all repair receipts for record-keeping</span>
            </li>
          </ul>
        </div>

        {/* Action Buttons */}
        <div className="flex gap-4 mt-8 justify-center">
          <button
            onClick={() => router.push('/upload')}
            className="btn btn-primary px-8 py-3"
          >
            New Inspection
          </button>
          <button
            onClick={() => router.push('/')}
            className="btn bg-gray-600 text-white px-8 py-3 rounded"
          >
            Back to Dashboard
          </button>
        </div>
      </div>
    </div>
  )
}
