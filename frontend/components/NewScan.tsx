"use client";

import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { scansApi } from '@/lib/api';
import { 
  Target, ShieldAlert, Loader2, CheckCircle2,
  Lock, Search, Wifi, Cpu, ShieldCheck, Zap
} from 'lucide-react';

export default function NewScan({ onCreated, forceTool }: { onCreated: () => void, forceTool?: string }) {
  const [target, setTarget] = useState('');
  const [category, setCategory] = useState('configs');
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      await scansApi.create({
        target,
        type: "manual",
        sector: category,
        selected_tools: ["dorks", "nmap", "nuclei"],
        is_scheduled: false
      });
      setSuccess(true);
      setTimeout(() => { setSuccess(false); onCreated(); }, 2000);
    } catch (err: any) { 
      setError(err.response?.data?.detail || "Audit Fault: Verifique a posse do domínio para scanners ativos.");
    } finally { setLoading(false); }
  };

  const categories = [
    { id: 'credenciais', label: 'Credentials', icon: <Lock size={16} /> },
    { id: 'admin', label: 'Admin Panels', icon: <Search size={16} /> },
    { id: 'iot', label: 'IoT Devices', icon: <Wifi size={16} /> },
    { id: 'configs', label: 'Full Recon', icon: <Cpu size={16} /> },
  ];

  return (
    <div className="p-10">
      <div className="flex items-center gap-6 mb-12 pb-8 border-b border-white/5">
        <div className="w-16 h-16 bg-primary/10 rounded-[2rem] flex items-center justify-center text-primary shadow-[0_0_20px_rgba(37,99,235,0.1)]">
           <Target size={30} />
        </div>
        <div>
          <h2 className="text-3xl font-black text-white tracking-tighter">New Mission</h2>
          <p className="text-slate-500 text-xs font-bold uppercase tracking-widest">Configure os parâmetros de infiltração.</p>
        </div>
      </div>

      <form onSubmit={handleSubmit} className="space-y-12">
        <div className="space-y-4">
          <label className="text-[10px] font-black text-slate-500 uppercase tracking-[0.3em] ml-2">Primary Target Domain</label>
          <input 
            type="text" 
            value={target} 
            onChange={(e) => setTarget(e.target.value)} 
            placeholder="target-corp.com" 
            className="w-full p-6 bg-black border border-white/5 rounded-[2rem] text-white text-lg font-bold focus:border-primary/50 focus:ring-4 focus:ring-primary/5 outline-none transition-all placeholder:text-slate-800" 
            required 
          />
        </div>

        <div className="space-y-6">
           <label className="text-[10px] font-black text-slate-500 uppercase tracking-[0.3em] ml-2">Attack Vectors (Dork Categories)</label>
           <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              {categories.map((c) => (
                <button
                  key={c.id}
                  type="button"
                  onClick={() => setCategory(c.id)}
                  className={`flex flex-col items-center gap-4 p-6 rounded-[2rem] border transition-all ${
                    category === c.id 
                      ? 'bg-primary/10 border-primary/40 text-primary shadow-[0_0_30px_rgba(37,99,235,0.1)]' 
                      : 'bg-white/[0.02] border-white/5 text-slate-500 hover:border-white/10'
                  }`}
                >
                  {c.icon}
                  <span className="text-[10px] font-black uppercase tracking-tighter">{c.label}</span>
                </button>
              ))}
           </div>
        </div>

        {error && (
          <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="p-6 bg-red-500/5 border border-red-500/20 rounded-3xl flex items-center gap-4 text-red-500">
             <ShieldAlert size={20} />
             <p className="text-xs font-bold font-mono tracking-tight">{error}</p>
          </motion.div>
        )}

        <div className="p-8 bg-primary/5 border border-primary/10 rounded-[2rem]">
           <div className="flex gap-4 items-start">
              <ShieldCheck size={20} className="text-primary mt-1 shrink-0" />
              <p className="text-[11px] font-medium text-slate-400 leading-relaxed italic">
                Ao iniciar, você confirma ter autorização legal. O sistema executará Nmap Agressivo, Nuclei CVE Engine e Dork Builder em paralelo.
              </p>
           </div>
        </div>

        <button 
          type="submit" 
          disabled={loading || !target} 
          className={`w-full py-6 rounded-[2rem] font-black text-xs uppercase tracking-[0.3em] transition-all flex items-center justify-center gap-4 shadow-2xl active:scale-95 ${
            success ? 'bg-green-600 text-white' : 'bg-primary hover:bg-primary-hover text-white disabled:bg-white/5 disabled:text-slate-700'
          }`}
        >
          {loading ? <Loader2 className="animate-spin" size={20} /> : success ? <><CheckCircle2 size={20} /> Deploying Task</> : <><Zap size={20} /> Engage Attack Engines</>}
        </button>
      </form>
    </div>
  );
}
