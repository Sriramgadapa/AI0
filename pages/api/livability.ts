import type { NextApiRequest, NextApiResponse } from 'next'

interface LiveabilityResult {
  score: number
  status: string
  occupancy: string
  recommendations: string[]
}

export default function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' })
  }

  try {
    const { defects } = req.body

    const weights = {
      Structural: 5.0,
      Electrical: 10.0,
      Moisture: 3.0,
      Cosmetic: 0.5,
    }

    let totalPenalty = 0
    let criticalPenalty = 0

    if (Array.isArray(defects)) {
      defects.forEach((defect) => {
        const weight = weights[defect.category as keyof typeof weights] || 1
        const penalty = weight * defect.severity
        totalPenalty += penalty

        if (defect.category === 'Electrical' && defect.severity >= 4) {
        criticalPenalty += 50
      }
      })
    }

    const score = Math.max(0, Math.min(100, 100 - (totalPenalty + criticalPenalty)))

    let status = 'Green'
    let occupancy = 'Safe to Occupy'
    const recommendations = []

    if (score >= 80) {
      status = 'Green'
      occupancy = '✓ Safe to Occupy'
      recommendations.push('✓ Property passes safety inspection')
      recommendations.push('✓ No immediate action required')
    } else if (score >= 60) {
      status = 'Yellow'
      occupancy = '⚠ Occupancy with Caution'
      recommendations.push('⚠ Address defects within 30 days')
      recommendations.push('⚠ Schedule follow-up inspection')
      recommendations.push('⚠ Obtain contractor estimates')
    } else {
      status = 'Red'
      occupancy = '✗ DO NOT OCCUPY'
      recommendations.push('✗ Immediate repairs required')
      recommendations.push('✗ Professional assessment mandatory')
      recommendations.push('✗ Isolate affected areas')
    }

    res.status(200).json({
      score: Math.round(score * 10) / 10,
      status,
      occupancy,
      recommendations,
    })
  } catch (error: any) {
    res.status(500).json({ error: error.message })
  }
}
