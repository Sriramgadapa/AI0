'use client'

import React, { useState } from 'react'
import { useRouter } from 'next/router'
import Link from 'next/link'

export default function Upload() {
  const router = useRouter()
  const [loading, setLoading] = useState(false)
  const [propertyId, setPropertyId] = useState('')
  const [roomId, setRoomId] = useState('')
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setError('')

    try {
      // Simulate defect detection
      const detectRes = await fetch('/api/detect', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ frameData: 'simulated' }),
      })
      const detects = await detectRes.json()

      // Calculate livability
      const livabilityRes = await fetch('/api/livability', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          defects: detects.defects.map((d: any) => ({
            severity: d.severity,
            category: d.type === 'electrical_hazard' ? 'Electrical' : 'Structural',
          })),
        }),
      })
      const livability = await livabilityRes.json()

      // Save to database
      const inspectionRes = await fetch('/api/inspections', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          property_id: propertyId,
          room_id: roomId,
          defects: detects.defects,
          livability_score: livability.score,
          status: livability.status,
        }),
      })
      const inspection = await inspectionRes.json()

      setSuccess('✓ Inspection completed successfully!')
      // Redirect to results
      setTimeout(() => {
        router.push(`/results/${inspection.id}`)
      }, 1500)
    } catch (err: any) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-900">
      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-black/50 backdrop-blur-xl border-b border-white/10">
        <div className="container flex justify-between items-center py-4">
          <Link href="/" className="text-3xl font-bold gradient-text">🛡️ Sentinal AI</Link>
          <Link href="/" className="text-gray-300 hover:text-white transition">← Back</Link>
        </div>
      </nav>

      {/* Upload Form */}
      <div className="container py-20 max-w-2xl mx-auto">
        <div className="mb-12 text-center">
          <h2 className="text-5xl font-black text-white mb-2">New Inspection</h2>
          <p className="text-gray-400 text-lg">Enter property details and upload video for analysis</p>
        </div>

        <div className="glass-card rounded-2xl p-8">
          {error && (
            <div className="bg-red-500/20 border border-red-400 text-red-200 px-6 py-4 rounded-xl mb-6 flex items-center gap-3">
              <span className="text-2xl">⚠️</span>
              <span>{error}</span>
            </div>
          )}

          {success && (
            <div className="bg-green-500/20 border border-green-400 text-green-200 px-6 py-4 rounded-xl mb-6 flex items-center gap-3 animate-pulse">
              <span className="text-2xl">✓</span>
              <span>{success}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-6">
            <div>
              <label className="block text-sm font-bold text-white mb-3 uppercase tracking-wide">Property ID</label>
              <input
                type="text"
                value={propertyId}
                onChange={(e) => setPropertyId(e.target.value)}
                placeholder="e.g., PROP-12345"
                required
                className="w-full px-6 py-3 bg-white/10 border border-white/20 rounded-xl text-white placeholder-gray-500 focus:outline-none focus:border-blue-400 focus:ring-2 focus:ring-blue-400/20 transition"
              />
            </div>

            <div>
              <label className="block text-sm font-bold text-white mb-3 uppercase tracking-wide">Room / Area ID</label>
              <select
                value={roomId}
                onChange={(e) => setRoomId(e.target.value)}
                required
                className="w-full px-6 py-3 bg-white/10 border border-white/20 rounded-xl text-white focus:outline-none focus:border-blue-400 focus:ring-2 focus:ring-blue-400/20 transition"
              >
                <option value="">Select Room Type</option>
                <option value="KITCHEN">Kitchen</option>
                <option value="BEDROOM">Bedroom</option>
                <option value="BATHROOM">Bathroom</option>
                <option value="LIVING_ROOM">Living Room</option>
                <option value="BASEMENT">Basement</option>
                <option value="ATTIC">Attic</option>
                <option value="GARAGE">Garage</option>
                <option value="OTHER">Other</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-bold text-white mb-3 uppercase tracking-wide">Video File (Optional)</label>
              <div className="relative">
                <input
                  type="file"
                  accept="video/*"
                  className="hidden"
                  id="video-input"
                />
                <label htmlFor="video-input" className="block w-full px-6 py-8 border-2 border-dashed border-white/30 rounded-xl hover:border-blue-400 hover:bg-blue-400/5 transition cursor-pointer text-center">
                  <div className="text-4xl mb-3">📹</div>
                  <p className="text-white font-semibold">Click to upload or drag and drop</p>
                  <p className="text-gray-400 text-sm">MP4, WebM, or other video format</p>
                </label>
              </div>
            </div>

            <button
              type="submit"
              disabled={loading || !propertyId || !roomId}
              className="w-full btn-primary py-4 font-bold text-lg rounded-xl disabled:opacity-50 disabled:cursor-not-allowed hover:shadow-2xl transition transform hover:scale-105"
            >
              {loading ? (
                <span className="flex items-center justify-center gap-2">
                  <span className="animate-spin">⏳</span>
                  Analyzing Video...
                </span>
              ) : (
                '▶ Start Inspection'
              )}
            </button>

            <div className="pt-6 border-t border-white/10">
              <p className="text-xs text-gray-500 text-center">
                This will analyze the video for defects, calculate livability score, and generate a detailed report.
              </p>
            </div>
          </form>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-3 gap-4 mt-12">
          <div className="glass-card rounded-xl p-4 text-center">
            <div className="text-3xl mb-2">⚡</div>
            <p className="text-gray-400 text-sm">5-10s Analysis</p>
          </div>
          <div className="glass-card rounded-xl p-4 text-center">
            <div className="text-3xl mb-2">🎯</div>
            <p className="text-gray-400 text-sm">99% Accurate</p>
          </div>
          <div className="glass-card rounded-xl p-4 text-center">
            <div className="text-3xl mb-2">📊</div>
            <p className="text-gray-400 text-sm">Instant Report</p>
          </div>
        </div>
      </div>
    </div>
  )
}
