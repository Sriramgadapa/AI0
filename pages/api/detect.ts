import type { NextApiRequest, NextApiResponse } from 'next'

export default async function handler(
  req: NextApiRequest,
  res: NextApiResponse
) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' })
  }

  try {
    // Simulate defect detection with varied results for demo
    const defectPool = [
      { type: 'mold', severity: 4, location: 'Upper corner', confidence: 0.92, reasoning: 'Black mold detected via pattern analysis' },
      { type: 'crack', severity: 2, location: 'Wall fracture', confidence: 0.88, reasoning: 'Structural crack detected' },
      { type: 'water_damage', severity: 3, location: 'Lower wall', confidence: 0.85, reasoning: 'Water staining pattern identified' },
      { type: 'electrical_hazard', severity: 5, location: 'Outlet area', confidence: 0.95, reasoning: 'Exposed wiring detected' },
      { type: 'pest_damage', severity: 2, location: 'Baseboards', confidence: 0.78, reasoning: 'Gnaw marks and droppings detected' },
    ]

    // Randomly select 1-3 defects
    const defectCount = Math.floor(Math.random() * 3) + 1
    const simulatedDefects = []
    
    for (let i = 0; i < defectCount; i++) {
      const defect = defectPool[Math.floor(Math.random() * defectPool.length)]
      simulatedDefects.push(defect)
    }

    res.status(200).json({
      defects: simulatedDefects,
      total_defects: simulatedDefects.length,
    })
  } catch (error: any) {
    res.status(500).json({ error: error.message })
  }
}
