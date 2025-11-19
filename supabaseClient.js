import { createClient } from 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm'

// 1. Paste your credentials from the Supabase dashboard
const SUPABASE_URL = 'https://uusnmuuysekydjtkkjjb.supabase.co'
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InV1c25tdXV5c2VreWRqdGtrampiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjM0Mjc3MDksImV4cCI6MjA3OTAwMzcwOX0.6rRP22MpPe4QYL-Ibx-k764aS1AyT3X2OwSrytKU5sY'

// 2. Create the Supabase client
// This 'supabase' object is what you'll use to interact with your database
export const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY)