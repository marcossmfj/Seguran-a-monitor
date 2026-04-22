"use client";

import React, { useState } from 'react';
import useSWR from 'swr';
import { scansApi } from '@/lib/api';
import NewScan from '@/components/NewScan';
import ManualTerminal from '@/components/ManualTerminal';
import Link from 'next/link';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  LayoutDashboard, Search, Globe, ShieldAlert, 
  Activity, Trash2, ChevronRight, Zap, Database, 
  AlertTriangle, CheckCircle2, ShieldCheck, TrendingUp, TerminalSquare
} from 'lucide-react';

const fetcher = (url: string) => scansApi.list().then(res => res.data);
const alertsFetcher = (url: string) => scansApi.alerts().then(res => res.data);

export default function Dashboard() {
  const [activeTab, setActiveTab] = useState('overview');
  
  const { data: scans = [], mutate: mutateScans } = useSWR('/api/v1/scans/', fetcher, {
    refreshInterval: 5000,
  });

  const { data: alerts = [] } = useSWR('/api/v1/scans/alerts', alertsFetcher, {
    refreshInterval: 5000,
  });

  const handleDelete = async (id: number) => {
    if (confirm("Deseja realmente excluir este scan?")) {
      await scansApi.delete(id);
      mutateScans();
    }
  };

  const calculateScore = () => {
    if (scans.length === 0) return 'A';
    const criticals = alerts.filter((a: any) => a.severity.toLowerCase() === 'critical').length;
    const highs = alerts.filter((a: any) => a.severity.toLowerCase() === 'high').length;
    
    if (criticals > 0) return 'F';
    if (highs > 2) return 'D';
    if (highs > 0) return 'C';
    if (alerts.length > 5) return 'B';
    return 'A';
  };

  const score = calculateScore();
  const scoreColor = {
    'A': 'text-green-500',
    'B': 'text-blue-500',
    'C': 'text-yellow-500',
    'D': 'text-orange-500',
    'F': 'text-red-500',
  }[score];

  const tabs = [
    { id: 'overview', label: 'Visão Completa', icon: <LayoutDashboard size={18} /> },
    { id: 'dorks', label: 'Dork Builder', icon: <Search size={18} /> },
    { id: 'nmap', label: 'Infra Scan', icon: <Globe size={18} /> },
    { id: 'vuln', label: 'Nuclei Engine', icon: <ShieldAlert size={18} /> },
    { id: 'osint', label: 'OSINT Data', icon: <Database size={18} /> },
    { id: 'terminal', label: 'Terminal Manual', icon: <TerminalSquare size={18} /> },
  ];

  return (
    <div className="min-h-screen bg-background text-foreground flex overflow-hidden">
      
      {/* Sidebar Cyber-Dark */}
      <aside className="w-72 border-r border-white/5 bg-black/40 backdrop-blur-xl flex flex-col h-screen sticky top-0 z-50">
        <div className="p-8">
          <motion.div 
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            className="flex items-center gap-4 mb-12"
          >
            <div className="w-10 h-10 bg-primary rounded-2xl flex items-center justify-center shadow-lg shadow-primary/20">
              <Zap size={20} className="text-white fill-current" />
            </div>
            <div>
              <h1 className="text-xl font-bold tracking-tighter">SurfaceGuard</h1>
              <span className="text-[10px] font-black uppercase tracking-[0.2em] text-primary/80">Intelligence AI</span>
            </div>
          </motion.div>

          <nav className="space-y-2">
            {tabs.map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`w-full flex items-center gap-4 px-5 py-4 rounded-2xl text-sm font-semibold transition-all duration-300 ${
                  activeTab === tab.id 
                    ? 'bg-white/5 text-white shadow-[0_0_20px_rgba(255,255,255,0.02)] border border-white/10' 
                    : 'text-slate-500 hover:text-slate-300 hover:bg-white/[0.02]'
                }`}
              >
                <span className={activeTab === tab.id ? 'text-primary' : ''}>{tab.icon}</span>
                {tab.label}
              </button>
            ))}
          </nav>
        </div>

        <div className="mt-auto p-8">
          <div className="cyber-card !p-4 flex items-center gap-4 bg-primary/5 border-primary/10">
            <div className="w-2 h-2 rounded-full bg-green-500 animate-pulse shadow-[0_0_10px_#22c55e]"></div>
            <span className="text-[10px] font-bold uppercase tracking-widest text-slate-400">System Verified</span>
          </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 p-10 overflow-y-auto">
        <header className="flex justify-between items-end mb-12">
          <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}>
            <h2 className="text-4xl font-bold tracking-tight mb-2">
              {tabs.find(t => t.id === activeTab)?.label}
            </h2>
            <div className="flex items-center gap-2 text-slate-500 text-sm">
              <Activity size={14} className="text-primary" />
              <span>{scans.length} Alvos monitorados em tempo real</span>
            </div>
          </motion.div>
          
          <div className="flex gap-4">
            <div className="cyber-card !p-3 !px-6 flex items-center gap-4">
               <div className="text-right">
                  <p className="text-[10px] font-black text-slate-500 uppercase">Uptime</p>
                  <p className="text-sm font-bold">99.9%</p>
               </div>
               <TrendingUp size={20} className="text-green-500" />
            </div>
          </div>
        </header>

        <AnimatePresence mode="wait">
          {activeTab === 'overview' ? (
            <motion.div 
              key="overview"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              className="space-y-10"
            >
              {/* Top KPIs Row */}
              <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
                <div className="cyber-card flex flex-col justify-between">
                  <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest mb-4">Security Score</p>
                  <div className="flex items-end justify-between">
                    <span className={`text-6xl font-black ${scoreColor}`}>{score}</span>
                    <ShieldCheck size={32} className={scoreColor} />
                  </div>
                </div>
                
                <div className="cyber-card">
                  <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest mb-4">Vulnerabilidades</p>
                  <div className="flex items-end justify-between">
                    <span className="text-5xl font-black text-white">{alerts.length}</span>
                    <AlertTriangle size={32} className="text-red-500" />
                  </div>
                </div>

                <div className="cyber-card">
                  <p className="text-[10px] font-black text-slate-500 uppercase tracking-widest mb-4">Perímetro</p>
                  <div className="flex items-end justify-between">
                    <span className="text-5xl font-black text-white">{scans.filter((s:any) => s.status === 'completed').length}</span>
                    <CheckCircle2 size={32} className="text-green-500" />
                  </div>
                </div>

                <div className="cyber-card bg-primary/5 border-primary/20">
                  <p className="text-[10px] font-black text-primary uppercase tracking-widest mb-4">Ativos em Scan</p>
                  <div className="flex items-end justify-between">
                    <span className="text-5xl font-black text-white">{scans.filter((s:any) => s.status === 'running').length}</span>
                    <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 4, ease: "linear" }}>
                      <Zap size={32} className="text-primary" />
                    </motion.div>
                  </div>
                </div>
              </div>

              {/* Activity Feed & Detailed List */}
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                <div className="lg:col-span-2 cyber-card !p-0 overflow-hidden">
                  <div className="p-6 border-b border-white/5 flex justify-between items-center">
                    <h3 className="font-bold text-sm uppercase tracking-widest text-slate-400">Feed de Atividade</h3>
                    <div className="flex gap-2">
                       <div className="w-2 h-2 rounded-full bg-primary animate-ping"></div>
                       <span className="text-[10px] font-bold text-primary uppercase">Live</span>
                    </div>
                  </div>
                  <div className="overflow-x-auto">
                    <table className="w-full text-left">
                      <thead>
                        <tr className="text-[10px] font-black text-slate-500 uppercase bg-white/[0.01]">
                          <th className="px-8 py-4">Alvo / Setor</th>
                          <th className="px-8 py-4">Status</th>
                          <th className="px-8 py-4">Etapa Atual</th>
                          <th className="px-8 py-4 text-right">Ações</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-white/5">
                        {scans.map((scan: any) => (
                          <tr key={scan.id} className="hover:bg-white/[0.02] transition-colors group">
                            <td className="px-8 py-6">
                              <p className="font-bold text-white">{scan.target}</p>
                              <p className="text-[10px] font-medium text-slate-500 uppercase mt-1">{scan.sector || 'Geral'}</p>
                            </td>
                            <td className="px-8 py-6">
                              <span className={`px-3 py-1 rounded-full text-[9px] font-black tracking-wider border ${
                                scan.status === 'completed' 
                                  ? 'bg-green-500/10 text-green-400 border-green-500/20' 
                                  : scan.status === 'running'
                                  ? 'bg-primary/10 text-primary border-primary/20'
                                  : 'bg-slate-500/10 text-slate-400 border-slate-500/20'
                              }`}>
                                {scan.status.toUpperCase()}
                              </span>
                            </td>
                            <td className="px-8 py-6">
                               <p className="text-xs text-slate-400 font-medium">{scan.current_step}</p>
                            </td>
                            <td className="px-8 py-6 text-right">
                              <div className="flex justify-end gap-3">
                                <Link href={`/scans/${scan.id}`} className="p-2.5 bg-white/5 hover:bg-white/10 rounded-xl transition-all">
                                  <ChevronRight size={16} />
                                </Link>
                                <button onClick={() => handleDelete(scan.id)} className="p-2.5 bg-red-500/5 hover:bg-red-500/20 text-red-500 rounded-xl transition-all">
                                  <Trash2 size={16} />
                                </button>
                              </div>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

                {/* Alerts Side Column */}
                <div className="space-y-6">
                  <div className="cyber-card bg-red-500/[0.02] border-red-500/10">
                    <h3 className="font-bold text-sm uppercase tracking-widest text-red-500 mb-6 flex items-center gap-2">
                      <AlertTriangle size={16} />
                      Alertas Críticos
                    </h3>
                    <div className="space-y-4">
                      {alerts.filter((a:any) => a.severity.toLowerCase() === 'critical').length === 0 ? (
                        <div className="py-12 text-center text-slate-600">
                           <ShieldCheck size={40} className="mx-auto mb-4 opacity-20" />
                           <p className="text-[10px] font-bold uppercase tracking-widest">Nenhuma ameaça crítica</p>
                        </div>
                      ) : (
                        alerts.map((alert: any) => (
                          <div key={alert.id} className="p-4 bg-black/40 border border-white/5 rounded-2xl border-l-4 border-l-red-600">
                            <p className="text-[9px] font-black text-red-500 uppercase mb-1">{alert.severity}</p>
                            <p className="text-xs font-bold text-slate-200 leading-tight mb-3">{alert.message}</p>
                            <Link href={`/scans/${alert.scan_id}`} className="text-[9px] font-black text-primary uppercase hover:tracking-widest transition-all">Analisar Origem →</Link>
                          </div>
                        ))
                      )}
                    </div>
                  </div>
                </div>
              </div>
            </motion.div>
          ) : activeTab === 'terminal' ? (
            <motion.div 
              key="terminal"
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              className="max-w-4xl"
            >
              <ManualTerminal />
            </motion.div>
          ) : (
            <motion.div 
              key="forms"
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              className="max-w-4xl"
            >
              <div className="cyber-card">
                 <NewScan 
                    onCreated={() => { setActiveTab('overview'); mutateScans(); }} 
                    forceTool={activeTab === 'vuln' ? 'nuclei' : activeTab}
                 />
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </main>
    </div>
  );
}
