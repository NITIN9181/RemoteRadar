import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

import "./globals.css";
import { Navigation } from "@/components/Navigation";

export const metadata: Metadata = {
  title: "RemoteRadar | Personal AI Job Scout",
  description: "AI-powered job aggregator and tracker for remote AI/ML and SDE roles.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${geistSans.variable} ${geistMono.variable} h-full antialiased`}
    >
      <body className="h-full bg-slate-950 text-slate-50 selection:bg-blue-500/30">
        <Navigation />
        <main className="pl-20 min-h-screen">
          <div className="max-w-7xl mx-auto px-8 py-12">
            {children}
          </div>
        </main>
      </body>
    </html>
  );
}
