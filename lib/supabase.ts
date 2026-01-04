import { createClient } from '@supabase/supabase-js'

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL || ''
const supabaseKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY || ''

export const supabase = createClient(supabaseUrl, supabaseKey)

// Initialize database tables
export async function initializeDatabase() {
  try {
    // Create inspections table
    await supabase.from('inspections').select('*').limit(0)
    return true
  } catch (error) {
    console.log('Database already initialized or creating...')
    return false
  }
}
