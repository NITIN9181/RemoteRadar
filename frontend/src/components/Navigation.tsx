// frontend/src/components/Navigation.tsx

'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  Radar, 
  Briefcase, 
  LayoutDashboard, 
  Settings, 
  History 
} from 'lucide-react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

const navItems = [
  { name: 'Dashboard', href: '/', icon: LayoutDashboard },
  { name: 'Job Feed', href: '/jobs', icon: Briefcase },
  { name: 'Application Tracker', href: '/tracker', icon: History },
  { name: 'Settings', href: '/settings', icon: Settings },
];

export function Navigation() {
  const pathname = usePathname();

  return (
    <nav className="fixed left-0 top-0 h-full w-20 flex flex-col items-center py-8 bg-slate-900 border-r border-slate-800 z-50 transition-all hover:w-64 group">
      <div className="mb-12 flex items-center justify-center">
        <div className="w-12 h-12 rounded-xl bg-blue-600 flex items-center justify-center text-white">
          <Radar className="w-8 h-8 animate-pulse" />
        </div>
        <span className="hidden group-hover:block ml-4 text-xl font-bold text-white whitespace-nowrap overflow-hidden">
          RemoteRadar
        </span>
      </div>

      <div className="flex-1 w-full px-4 space-y-4">
        {navItems.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.name}
              href={item.href}
              className={cn(
                "flex items-center p-3 rounded-xl transition-all duration-200 group/item",
                isActive 
                  ? "bg-blue-600 text-white shadow-lg shadow-blue-500/30" 
                  : "text-slate-400 hover:bg-slate-800 hover:text-white"
              )}
            >
              <item.icon className="w-6 h-6 min-w-[24px]" />
              <span className="hidden group-hover:block ml-4 font-medium whitespace-nowrap opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                {item.name}
              </span>
            </Link>
          );
        })}
      </div>

      <div className="mt-auto px-4 w-full">
        <div className="p-3 rounded-xl bg-slate-800/50 border border-slate-700/50 text-slate-400 flex items-center group-hover:justify-between">
           <div className="w-8 h-8 rounded-full bg-slate-700 flex items-center justify-center font-bold text-xs">
             NS
           </div>
           <span className="hidden group-hover:block ml-2 text-xs font-medium truncate">
             Personal Tool
           </span>
        </div>
      </div>
    </nav>
  );
}
