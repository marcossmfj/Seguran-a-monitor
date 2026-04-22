"use client";

import React from 'react';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { 
  Zap, Shield, Search, Database, 
  ArrowRight, Terminal, Github, Globe
} from 'lucide-react';

export default function Home() {
  return (
    <main className="min-h-screen bg-background selection:bg-primary selection:text-white overflow-x-hidden">
      
      {/* Background Orbs */}
      <div className="fixed top-[-10%] left-[-10%] w-[40%] h-[40%] bg-primary/10 rounded-full blur-[120px] -z-10 animate-pulse"></div>
      <div className="fixed bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-purple-500/10 rounded-full blur-[120px] -z-10"></div>

      {/* Nav */}
      <nav className="flex justify-between items-center px-10 py-8 max-w-7xl mx-auto">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 bg-primary rounded-xl flex items-center justify-center">
            <Zap size={18} className="text-white fill-current" />
          </div>
          <span className="font-bold tracking-tighter text-lg">SurfaceGuard</span>
        </div>
        <div className="hidden md:flex gap-10 text-xs font-bold uppercase tracking-widest text-slate-500">
           <a href="#" className="hover:text-primary transition-colors">Features</a>
           <a href="#" className="hover:text-primary transition-colors">Docs</a>
           <a href="#" className="hover:text-primary transition-colors">Pricing</a>
        </div>
        <Link href="/dashboard" className="cyber-button text-xs uppercase tracking-widest !px-8">
           Acessar Plataforma
        </Link>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-10 pt-20 pb-40 flex flex-col items-center text-center">
        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/5 border border-white/10 text-[10px] font-black uppercase tracking-[0.2em] text-primary mb-10"
        >
          <span className="relative flex h-2 w-2">
            <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-primary opacity-75"></span>
            <span className="relative inline-flex rounded-full h-2 w-2 bg-primary"></span>
          </span>
          Nova Versão 2.0 Disponível
        </motion.div>

        <motion.h1 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="text-6xl md:text-8xl font-black tracking-tighter text-white mb-8 leading-[0.9]"
        >
          Proteja sua <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary to-purple-500">Superfície</span> de Ataque.
        </motion.h1>

        <motion.p 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="text-slate-400 text-lg md:text-xl max-w-2xl mb-12 font-medium"
        >
          A plataforma SaaS definitiva para monitoramento contínuo, detecção de segredos e auditoria ofensiva automatizada em escala global.
        </motion.p>

        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="flex flex-col md:flex-row gap-6"
        >
          <Link href="/dashboard" className="cyber-button !py-4 !px-12 !text-base flex items-center gap-3">
             Começar Gratuitamente <ArrowRight size={20} />
          </Link>
          <button className="px-12 py-4 rounded-full border border-white/10 bg-white/5 hover:bg-white/10 text-white font-bold transition-all flex items-center gap-3">
             <Terminal size={20} /> Ver Demo Interativa
          </button>
        </motion.div>
      </section>

      {/* Bento Grid Features */}
      <section className="max-w-7xl mx-auto px-10 pb-40">
         <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="cyber-card md:col-span-2 flex flex-col justify-between min-h-[300px]">
               <div className="w-12 h-12 bg-primary/10 rounded-2xl flex items-center justify-center text-primary mb-6">
                  <Globe size={24} />
               </div>
               <div>
                  <h3 className="text-2xl font-bold text-white mb-2">Visibilidade Global</h3>
                  <p className="text-slate-400">Mapeie toda a sua infraestrutura externa com motores OSINT de alta performance.</p>
               </div>
            </div>
            <div className="cyber-card flex flex-col justify-between min-h-[300px]">
               <div className="w-12 h-12 bg-purple-500/10 rounded-2xl flex items-center justify-center text-purple-500 mb-6">
                  <Shield size={24} />
               </div>
               <div>
                  <h3 className="text-2xl font-bold text-white mb-2">Ownership Gate</h3>
                  <p className="text-slate-400">Segurança legal garantida com validação obrigatória de posse de domínio.</p>
               </div>
            </div>
            <div className="cyber-card flex flex-col justify-between min-h-[300px]">
               <div className="w-12 h-12 bg-yellow-500/10 rounded-2xl flex items-center justify-center text-yellow-500 mb-6">
                  <Database size={24} />
               </div>
               <div>
                  <h3 className="text-2xl font-bold text-white mb-2">Key Scanner</h3>
                  <p className="text-slate-400">Detecção de chaves AWS, Google e segredos em tempo recorde.</p>
               </div>
            </div>
            <div className="cyber-card md:col-span-2 flex flex-col justify-between min-h-[300px]">
               <div className="w-12 h-12 bg-red-500/10 rounded-2xl flex items-center justify-center text-red-500 mb-6">
                  <Terminal size={24} />
               </div>
               <div>
                  <h3 className="text-2xl font-bold text-white mb-2">Continuous Watch</h3>
                  <p className="text-slate-400">Agende varreduras diárias e receba alertas críticos instantaneamente no seu feed.</p>
               </div>
            </div>
         </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/5 py-20">
         <div className="max-w-7xl mx-auto px-10 flex flex-col md:flex-row justify-between items-center gap-10">
            <div className="flex items-center gap-3">
               <div className="w-6 h-6 bg-slate-800 rounded flex items-center justify-center">
                  <Zap size={12} className="text-slate-400 fill-current" />
               </div>
               <span className="font-bold tracking-tighter text-slate-400">SurfaceGuard AI</span>
            </div>
            <div className="text-slate-600 text-[10px] font-black uppercase tracking-[0.3em]">
               &copy; 2026 Powered by HK Security Systems
            </div>
            <div className="flex gap-6 text-slate-500">
               <Github size={20} className="hover:text-white cursor-pointer" />
               <Globe size={20} className="hover:text-white cursor-pointer" />
            </div>
         </div>
      </footer>
    </main>
  );
}
