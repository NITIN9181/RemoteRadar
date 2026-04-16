import { createClient } from '@/utils/supabase/server'
import { cookies } from 'next/headers'

export default async function Page() {
  const cookieStore = await cookies()
  const supabase = createClient(cookieStore)

  // This is a test page to verify Supabase connection
  // It tries to select from 'todos' which might not exist yet
  const { data: todos, error } = await supabase.from('todos').select()

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">Supabase Connection Test</h1>
      {error ? (
        <div className="p-4 bg-red-100 text-red-700 rounded">
          Error: {error.message}
        </div>
      ) : (
        <ul className="list-disc pl-5">
          {todos?.map((todo) => (
            <li key={todo.id}>{todo.name}</li>
          ))}
          {todos?.length === 0 && <li>No todos found (but connection worked!).</li>}
        </ul>
      )}
    </div>
  )
}
