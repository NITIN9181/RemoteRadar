// frontend/src/app/settings/page.tsx

import { User, Shield, Bell, Zap } from 'lucide-react';

export default function SettingsPage() {
  return (
    <div className="space-y-8 max-w-4xl">
      <header>
        <h1 className="text-4xl font-bold text-white tracking-tight">Settings</h1>
        <p className="mt-2 text-slate-400">Configure your profile, matching criteria, and alerts.</p>
      </header>

      <div className="space-y-6">
        {[
          { name: 'Profile & Skills', desc: 'Update your resume skills and target roles', icon: User },
          { name: 'Matching Engine', desc: 'Fine-tune relevance scores and India-eligibility filters', icon: Zap },
          { name: 'Notifications', desc: 'Email alerts and frequency settings', icon: Bell },
          { name: 'Security & API', desc: 'Manage Supabase and LLM credentials', icon: Shield },
        ].map((section) => (
          <div key={section.name} className="p-6 rounded-2xl bg-slate-900 border border-slate-800 flex items-start gap-4 hover:border-slate-700 transition-all cursor-pointer group">
            <div className="p-3 rounded-xl bg-slate-800 text-slate-400 group-hover:text-blue-500 transition-colors">
              <section.icon className="w-6 h-6" />
            </div>
            <div>
              <h3 className="text-lg font-semibold text-white">{section.name}</h3>
              <p className="text-slate-400 text-sm mt-1">{section.desc}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
