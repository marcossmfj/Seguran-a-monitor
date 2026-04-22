"use client";

import React, { useState, useEffect, useRef } from 'react';
import { scansApi } from '@/lib/api';
import Link from 'next/link';
import { useParams } from 'next/navigation';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  FileDown, ShieldCheck, ShieldAlert, Loader2, Terminal,
  ExternalLink, ChevronLeft, Target, Zap, Database, 
  Clock, Server, Fingerprint, Activity
} from 'lucide-react';

export default function ScanDetails() {
  const { id } = useParams();
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const consoleRef = useRef<HTMLDivElement>(null);

  const fetchDetails = async () => {
    try {
      const response = await scansApi.get(Number(id));
      setData(response.data);
    } catch (error) { console.error(error); } 
    finally { setLoading(false); }
  };

  useEffect(() => {
    fetchDetails();
    const interval = setInterval(fetchDetails, 3000);
    return () => clearInterval(interval);
  }, [id]);

  useEffect(() => {
    if (consoleRef.current) {
      consoleRef.current.scrollTop = consoleRef.current.scrollHeight;
    }
  }, [data?.scan?.logs]);

  if (loading) return (
    <div className="min-h-screen bg-background flex flex-col items-center justify-center gap-6">
      <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 2, ease: "linear" }} className="text-primary">
        <Zap size={48} fill="currentColor" />
      </motion.div>
      <p className="text-slate-500 font-black uppercase tracking-[0.3em] text-[10px] animate-pulse">Estabelecendo Conexão de Túnel...</p>
    </div>
  );

  if (!data) return null;
  const { scan, findings } = data;

  return (
    <div className="min-h-screen bg-background text-foreground p-10">
      <div className="max-w-7xl mx-auto">
        
        {/* Header Extremo */}
        <header className="flex flex-col md:flex-row justify-between items-start md:items-end gap-10 mb-20">
          <motion.div initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }}>
            <Link href="/dashboard" className="flex items-center gap-2 text-slate-500 hover:text-primary text-[10px] font-black uppercase tracking-widest mb-6 transition-all group">
              <ChevronLeft size={14} className="group-hover:-translate-x-1 transition-transform" /> 
              Centro de Comando
            </Link>
            <div className="flex items-center gap-6 mb-4">
               <div className="w-16 h-16 bg-primary/5 rounded-[2rem] flex items-center justify-center border border-primary/20 shadow-[0_0_30px_rgba(37,99,235,0.1)]">
                  <Target size={32} className="text-primary" />
               </div>
               <div>
                  <h1 className="text-6xl font-black text-white tracking-tighter leading-none">{scan.target}</h1>
                  <div className="flex items-center gap-4 mt-4 text-[10px] font-bold text-slate-500 uppercase tracking-widest">
                    <span className="flex items-center gap-2"><Clock size={12} className="text-primary" /> {new Date(scan.created_at).toLocaleTimeString()}</span>
                    <span className="flex items-center gap-2"><Fingerprint size={12} className="text-primary" /> {scan.sector}</span>
                  </div>
               </div>
            </div>
          </motion.div>

          <div className="flex gap-4">
             <a href={scansApi.downloadReport(scan.id)} target="_blank" className="cyber-button !bg-white/5 border border-white/10 flex items-center gap-3">
               <FileDown size={18} /> Exportar PoC
             </a>
             <div className={`px-10 py-4 rounded-[2rem] font-black text-[10px] uppercase tracking-[0.2em] border shadow-2xl flex items-center gap-3 ${
               scan.status === 'completed' ? 'bg-green-500/10 text-green-400 border-green-500/20' : 'bg-primary/10 text-primary border-primary/20'
             }`}>
               <span className={`w-2 h-2 rounded-full ${scan.status === 'completed' ? 'bg-green-500' : 'bg-primary animate-ping'}`}></span>
               {scan.status}
             </div>
          </div>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10">
          
          {/* Live Console - Estética Hacker */}
          <div className="lg:col-span-12">
            <div className="cyber-card !p-0 overflow-hidden border-primary/20 bg-black shadow-[0_0_50px_rgba(37,99,235,0.05)]">
               <div className="px-6 py-4 border-b border-white/5 bg-white/[0.02] flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <Terminal size={16} className="text-primary" />
                    <span className="text-[10px] font-black uppercase tracking-widest text-slate-400">Live Mission Console</span>
                  </div>
                  <div className="flex gap-1.5">
                    <div className="w-2.5 h-2.5 rounded-full bg-red-500/20"></div>
                    <div className="w-2.5 h-2.5 rounded-full bg-yellow-500/20"></div>
                    <div className="w-2.5 h-2.5 rounded-full bg-green-500/20"></div>
                  </div>
               </div>
               <div 
                  ref={consoleRef}
                  className="p-6 h-64 overflow-y-auto font-mono text-xs leading-relaxed text-primary/80 scroll-smooth bg-[#02040a]"
               >
                  {scan.logs?.split('\n').map((log: string, i: number) => (
                    <div key={i} className="mb-1">
                      <span className="text-slate-700 mr-2 opacity-50">{">"}</span>
                      {log}
                    </div>
                  ))}
                  {scan.status === 'running' && (
                    <div className="flex items-center gap-2 animate-pulse mt-4">
                       <div className="w-1.5 h-4 bg-primary"></div>
                       <span className="text-[10px] font-bold uppercase tracking-widest">Aguardando output dos motores...</span>
                    </div>
                  )}
               </div>
            </div>
          </div>

          {/* Achados e PoCs */}
          <div className="lg:col-span-8 space-y-8">
            <h2 className="text-2xl font-black text-white flex items-center gap-4">
               <Activity size={24} className="text-primary" /> 
               Vulnerabilidades Encontradas
            </h2>
            
            {findings.map((f: any) => (
              <motion.div key={f.id} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="cyber-card group hover:border-primary/50 !p-8">
                <div className="flex justify-between items-start mb-6">
                   <h3 className="text-2xl font-bold text-white group-hover:text-primary transition-colors">{f.title}</h3>
                   <span className="px-4 py-1 rounded-full text-[9px] font-black uppercase tracking-widest bg-primary/10 text-primary border border-primary/20">
                     {f.severity}
                   </span>
                </div>
                <p className="text-slate-400 text-sm mb-8 leading-relaxed">{f.description}</p>
                
                <div className="bg-black/60 border border-white/5 rounded-3xl overflow-hidden">
                   <div className="px-6 py-3 bg-white/5 border-b border-white/5 flex items-center justify-between">
                      <span className="text-[9px] font-black uppercase tracking-widest text-slate-500">Prova de Conceito (PoC)</span>
                      <ShieldAlert size={14} className="text-primary" />
                   </div>
                   <pre className="p-6 text-[11px] font-mono text-green-500/80 overflow-x-auto whitespace-pre-wrap">
                     {f.poc || "Reconhecimento passivo concluído. Nenhuma PoC direta gerada."}
                   </pre>
                </div>
              </motion.div>
            ))}
          </div>

          {/* Sidebar de Status */}
          <div className="lg:col-span-4 space-y-8">
            <div className="cyber-card bg-primary/5 border-primary/20 shadow-[0_0_40px_rgba(37,99,235,0.1)]">
               <h3 className="text-xs font-black text-white uppercase tracking-[0.2em] mb-8 flex items-center gap-3">
                 <Server size={18} className="text-primary" /> State Monitoring
               </h3>
               <div className="space-y-6">
                  {['DNS_QUERY', 'SSL_HANDSHAKE', 'PORT_SCAN', 'VULN_DISCOVERY'].map((step) => (
                    <div key={step} className="flex items-center justify-between">
                       <span className="text-[10px] font-bold text-slate-500 uppercase">{step}</span>
                       <div className="flex items-center gap-2">
                          <span className="text-[10px] font-mono text-green-500">OK</span>
                          <div className="w-1.5 h-1.5 rounded-full bg-green-500 shadow-[0_0_8px_#22c55e]"></div>
                       </div>
                    </div>
                  ))}
               </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  );
}
