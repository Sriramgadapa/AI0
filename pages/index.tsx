'use client'

import React, { useState, useEffect } from 'react'
import Link from 'next/link'

interface Inspection {
  id: string
  property_id: string
  room_id: string
  livability_score: number
  status: string
  defects?: any[]
  created_at: string
}

export default function Home() {
  const [inspections, setInspections] = useState<Inspection[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchInspections()
  }, [])

  const fetchInspections = async () => {
    try {
      const res = await fetch('/api/inspections')
      const data = await res.json()
      setInspections(data || [])
    } catch (error) {
      console.error('Failed to fetch inspections:', error)
    } finally {
      setLoading(false)
    }
  }

  const getScoreColor = (score: number) => {
    if (score >= 80) return 'from-green-400 to-emerald-500'
    if (score >= 60) return 'from-yellow-400 to-orange-500'
    return 'from-red-400 to-rose-500'
  }

  const getStatusBadge = (score: number) => {
    if (score >= 80) return { text: '✓ Safe', color: 'bg-green-100 text-green-800' }
    if (score >= 60) return { text: '⚠ Caution', color: 'bg-yellow-100 text-yellow-800' }
    return { text: '✗ Unsafe', color: 'bg-red-100 text-red-800' }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-900">
      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-black/50 backdrop-blur-xl border-b border-white/10">
        <div className="container flex justify-between items-center py-4">
          <h1 className="text-3xl font-bold gradient-text">🛡️ Sentinal AI</h1>
          <Link href="/upload" className="btn-primary px-6 py-2 rounded-lg font-semibold hover:shadow-lg transition">
            + New Inspection
          </Link>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container py-24 text-center">
        <div className="mb-8 animate-fade-in">
          <h2 className="text-6xl md:text-7xl font-black text-transparent bg-clip-text bg-gradient-to-r from-blue-400 via-purple-400 to-pink-400 mb-6">
            Property Safety Intelligence
          </h2>
          <p className="text-xl md:text-2xl text-gray-300 mb-12 max-w-3xl mx-auto">
            AI-Powered Defect Detection • Risk Scoring • Livability Analysis
          </p>
        </div>
        <div className="flex gap-4 justify-center">
          <Link href="/upload" className="btn-primary px-8 py-4 rounded-xl font-bold text-lg hover:shadow-2xl transition">
            Start Inspection
          </Link>
          <button onClick={fetchInspections} className="px-8 py-4 rounded-xl font-bold border-2 border-white/20 text-white hover:bg-white/10 transition">
            Refresh Data
          </button>
        </div>
      </section>

      {/* Recent Inspections */}
      <section className="container py-16 pb-32">
        <div className="mb-12">
          <h3 className="text-4xl font-bold text-white mb-2">Recent Inspections</h3>
          <p className="text-gray-400">Showing {inspections.length} inspection{inspections.length !== 1 ? 's' : ''}</p>
        </div>
        
        {loading ? (
          <div className="flex justify-center py-20">
            <div className="animate-spin rounded-full h-16 w-16 border-4 border-blue-400 border-t-purple-400"></div>
          </div>
        ) : inspections.length === 0 ? (
          <div className="glass-card text-center py-16 rounded-2xl">
            <div className="text-6xl mb-4">📋</div>
            <p className="text-gray-400 text-lg mb-6">No inspections yet. Create your first one!</p>
            <Link href="/upload" className="btn-primary px-8 py-3 rounded-lg font-bold inline-block hover:shadow-lg transition">
              Start First Inspection
            </Link>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {inspections.map((inspection) => {
              const badge = getStatusBadge(inspection.livability_score)
              const colors = getScoreColor(inspection.livability_score)
              return (
                <Link key={inspection.id} href={`/results/${inspection.id}`}>
                  <div className="glass-card rounded-2xl overflow-hidden hover:shadow-2xl hover:-translate-y-2 transition-all duration-300 cursor-pointer h-full">
                    <div className={`bg-gradient-to-r ${colors} h-2`}></div>
                    <div className="p-6">
                      <div className="flex justify-between items-start mb-4">
                        <div>
                          <p className="text-sm text-gray-500 mb-1">Property ID</p>
                          <p className="text-lg font-bold text-white">{inspection.property_id}</p>
                        </div>
                        <span className={`${badge.color} px-3 py-1 rounded-full text-xs font-bold`}>
                          {badge.text}
                        </span>
                      </div>
                      <div className="mb-6">
                        <p className="text-sm text-gray-500 mb-2">Livability Score</p>
                        <div className="flex items-baseline gap-2">
                          <span className={`text-4xl font-black bg-gradient-to-r ${colors} bg-clip-text text-transparent`}>
                            {inspection.livability_score}
                          </span>
                          <span className="text-gray-500">/100</span>
                        </div>
                      </div>
                      <div className="space-y-2 mb-4">
                        <p className="text-sm"><span className="text-gray-500">Room:</span> <span className="text-white font-semibold">{inspection.room_id}</span></p>
                        <p className="text-sm"><span className="text-gray-500">Defects:</span> <span className="text-white font-semibold">{inspection.defects?.length || 0}</span></p>
                      </div>
                      <p className="text-xs text-gray-500 pt-4 border-t border-white/10">
                        {new Date(inspection.created_at).toLocaleDateString('en-US', { 
                          month: 'short', 
                          day: 'numeric', 
                          year: 'numeric',
                          hour: '2-digit',
                          minute: '2-digit'
                        })}
                      </p>
                    </div>
                  </div>
                </Link>
              )
            })}
          </div>
        )}
      </section>

      {/* Stats */}
      <section className="container py-12 grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card text-center">
          <h4 className="text-3xl font-bold gradient-text mb-2">5-10s</h4>
          <p className="text-gray-600">Analysis Time</p>
        </div>
        <div className="card text-center">
          <h4 className="text-3xl font-bold gradient-text mb-2">85%+</h4>
          <p className="text-gray-600">Detection Accuracy</p>
        </div>
        <div className="card text-center">
          <h4 className="text-3xl font-bold gradient-text mb-2">100%</h4>
          <p className="text-gray-600">Uptime SLA</p>
        </div>
      </section>
    </div>
  )
}
