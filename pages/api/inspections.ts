import type { NextApiRequest, NextApiResponse } from 'next'

// 🚀 IN-MEMORY DATABASE - NO SUPABASE NEEDED FOR FAST DEMO!
let inspections: any[] = [
  {
    id: '1',
    property_id: 'DEMO-001',
    room_id: 'KITCHEN',
    defects: [{ type: 'mold', severity: 2, location: 'corner', confidence: 92 }],
    livability_score: 78,
    status: 'completed',
    created_at: new Date().toISOString(),
  },
]


export default async function handler(
  req: NextApiRequest,
  res: NextApiResponse
) {
  // GET all inspections
  if (req.method === 'GET') {
    res.status(200).json(inspections)
  }

  // POST new inspection
  else if (req.method === 'POST') {
    const { property_id, room_id, defects, livability_score, status } = req.body

    const newInspection = {
      id: Math.random().toString(36).substr(2, 9),
      property_id,
      room_id,
      defects,
      livability_score,
      status,
      created_at: new Date().toISOString(),
    }
    inspections.push(newInspection)
    res.status(201).json(newInspection)
  } else {
    res.status(405).json({ error: 'Method not allowed' })
  }
}
