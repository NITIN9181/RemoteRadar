// frontend/src/app/page.tsx

import { 
  Briefcase, 
  History, 
  TrendingUp, 
  AlertCircle 
} from 'lucide-react';

export default function Dashboard() {
  return (
    <div className="space-y-12">
      <header>
        <h1 className="text-4xl font-bold text-white tracking-tight">Dashboard</h1>
        <p className="mt-2 text-slate-400">Welcome back. Here's what's happening with your job search.</p>
      </header>

      {/* Stats Overview */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {[
          { name: 'Active Jobs', value: '42', icon: Briefcase, color: 'text-blue-500', bg: 'bg-blue-500/10' },
          { name: 'Applied', value: '12', icon: History, color: 'text-green-500', bg: 'bg-green-500/10' },
          { name: 'Interviews', value: '2', icon: TrendingUp, color: 'text-purple-500', bg: 'bg-purple-500/10' },
          { name: 'Match Score', value: '84%', icon: AlertCircle, color: 'text-orange-500', bg: 'bg-orange-500/10' },
        ].map((stat) => (
          <div key={stat.name} className="p-6 rounded-2xl bg-slate-900 border border-slate-800 transition-all hover:border-slate-700">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-slate-400">{stat.name}</p>
                <p className="mt-2 text-3xl font-bold text-white">{stat.value}</p>
              </div>
              <div className={`p-3 rounded-xl ${stat.bg} ${stat.color}`}>
                <stat.icon className="w-6 h-6" />
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Recent Activity / Jobs (Placeholders) */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 space-y-6">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-semibold text-white">Recommended Jobs</h2>
            <button className="text-sm font-medium text-blue-500 hover:text-blue-400">View all</button>
          </div>
          
          <div className="space-y-4">
            {[1, 2, 3].map((i) => (
              <div key={i} className="p-6 rounded-2xl bg-slate-900 border border-slate-800 animate-pulse">
                <div className="flex items-start gap-4">
                  <div className="w-12 h-12 rounded-xl bg-slate-800" />
                  <div className="flex-1 space-y-2">
                    <div className="h-4 w-1/4 bg-slate-800 rounded" />
                    <div className="h-3 w-1/3 bg-slate-800 rounded" />
                  </div>
                  <div className="w-16 h-6 bg-slate-800 rounded-full" />
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="space-y-6">
          <h2 className="text-xl font-semibold text-white">Application Status</h2>
          <div className="p-6 rounded-2xl bg-slate-900 border border-slate-800">
             <p className="text-sm text-slate-400 text-center py-12">
               No applications tracked yet. <br/>
               Found a job? Start tracking!
             </p>
          </div>
        </div>
      </div>
    </div>
  );
}
