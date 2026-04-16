// frontend/src/app/tracker/page.tsx

import { Plus, ListFilter, ClipboardList } from 'lucide-react';

export default function TrackerPage() {
  return (
    <div className="space-y-8">
      <header className="flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div>
          <h1 className="text-4xl font-bold text-white tracking-tight">Application Tracker</h1>
          <p className="mt-2 text-slate-400">Manage your active applications and interview stages.</p>
        </div>
        <div className="flex items-center gap-3">
           <button className="flex items-center gap-2 px-6 py-3 rounded-xl bg-blue-600 text-white hover:bg-blue-500 transition-all font-semibold shadow-lg shadow-blue-500/20">
             <Plus className="w-5 h-5" />
             New Application
           </button>
        </div>
      </header>

      {/* Kanban Board Placeholder or List */}
      <div className="flex flex-col items-center justify-center py-32 bg-slate-900/30 border border-slate-800 rounded-3xl">
         <div className="w-16 h-16 rounded-2xl bg-slate-800 flex items-center justify-center text-slate-500 mb-4">
           <ClipboardList className="w-8 h-8" />
         </div>
         <h3 className="text-xl font-medium text-white">No applications yet</h3>
         <p className="text-slate-500 mt-2">Start tracking jobs you've applied to here.</p>
      </div>
    </div>
  );
}
