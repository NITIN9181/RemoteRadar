// frontend/src/app/jobs/page.tsx

import { Search, Filter, RefreshCw } from 'lucide-react';

export default function JobsPage() {
  return (
    <div className="space-y-8">
      <header className="flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div>
          <h1 className="text-4xl font-bold text-white tracking-tight">Job Feed</h1>
          <p className="mt-2 text-slate-400">Curated remote opportunities matching your profile.</p>
        </div>
        <div className="flex items-center gap-3">
           <button className="flex items-center gap-2 px-4 py-2 rounded-xl bg-slate-900 border border-slate-800 text-slate-400 hover:text-white transition-all">
             <RefreshCw className="w-4 h-4" />
             Refresh
           </button>
           <button className="flex items-center gap-2 px-4 py-2 rounded-xl bg-blue-600 text-white hover:bg-blue-500 transition-all shadow-lg shadow-blue-500/20">
             <Filter className="w-4 h-4" />
             Filters
           </button>
        </div>
      </header>

      {/* Search Bar */}
      <div className="relative group">
        <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-500 group-focus-within:text-blue-500 transition-colors" />
        <input 
          type="text" 
          placeholder="Search jobs, companies, or skills..." 
          className="w-full bg-slate-900 border border-slate-800 rounded-2xl py-4 pl-12 pr-4 text-white placeholder:text-slate-600 focus:outline-none focus:ring-2 focus:ring-blue-500/50 transition-all"
        />
      </div>

      {/* Job List Grid */}
      <div className="grid grid-cols-1 gap-4">
        <div className="text-center py-24 bg-slate-900/50 border border-dashed border-slate-800 rounded-3xl">
           <p className="text-slate-500">
             Your job radar is scanning... <br/>
             Check back in a moment or trigger a manual refresh.
           </p>
        </div>
      </div>
    </div>
  );
}
