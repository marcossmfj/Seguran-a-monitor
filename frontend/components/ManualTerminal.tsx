import React, { useState } from 'react';
import { toolsApi } from '@/lib/api';
import { TerminalSquare, Play, Info, AlertTriangle, CheckCircle } from 'lucide-react';
import { motion } from 'framer-motion';

export default function ManualTerminal() {
  const [tool, setTool] = useState('curl');
  const [target, setTarget] = useState('');
  const [output, setOutput] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const toolsInfo = {
    curl: {
      name: "cURL (Headers HTTP)",
      desc: "O cURL é uma ferramenta de linha de comando para transferir dados. Aqui ele é usado para buscar os cabeçalhos HTTP do alvo (como Nginx, Apache, Cloudflare) de forma passiva.",
      example: "https://duvudazero.com.br",
      useCase: "Útil para descobrir qual servidor web a aplicação está rodando e verificar rapidamente se ele está online.",
    },
    nmap: {
      name: "Nmap (Fast Scan)",
      desc: "Nmap é o padrão da indústria para mapeamento de rede. Esta opção realiza um escaneamento rápido (-F) nas portas mais comuns.",
      example: "duvudazero.com.br ou 192.168.0.1",
      useCase: "Descobrir quais portas (como 80, 443, 22, 21) estão abertas no servidor.",
    },
    whois: {
      name: "Whois",
      desc: "Whois é um protocolo de consulta que retorna informações sobre o registro do domínio, como dono, data de criação e servidores DNS.",
      example: "duvudazero.com.br",
      useCase: "Investigar a propriedade de um domínio e descobrir os Name Servers durante a fase de reconhecimento (OSINT).",
    },
    ping: {
      name: "Ping",
      desc: "Envia pacotes ICMP para o alvo para verificar se ele está online e medindo o tempo de resposta (latência).",
      example: "duvudazero.com.br",
      useCase: "Teste básico de conectividade de rede para saber se o host está respondendo.",
    }
  };

  const handleRun = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!target) {
      setError("Por favor, insira um alvo válido.");
      return;
    }
    
    setLoading(true);
    setError('');
    setOutput('Iniciando execução aguarde...\n');
    
    try {
      const response = await toolsApi.run(tool, target);
      if (response.data.status === 'success') {
        setOutput(response.data.output);
      } else {
        setOutput(`[Erro]: ${response.data.output}`);
        setError(response.data.output);
      }
    } catch (err: any) {
      setError(err.response?.data?.detail || "Erro de conexão ao executar a ferramenta.");
      setOutput('');
    } finally {
      setLoading(false);
    }
  };

  const selectedInfo = toolsInfo[tool as keyof typeof toolsInfo];

  return (
    <div className="space-y-6">
      {/* Educational Section for Beginners */}
      <div className="p-6 bg-primary/5 border border-primary/20 rounded-2xl">
        <div className="flex items-start gap-4">
          <Info className="text-primary mt-1 flex-shrink-0" />
          <div>
            <h3 className="text-lg font-bold text-white mb-2">Para Iniciantes: {selectedInfo.name}</h3>
            <p className="text-sm text-slate-300 mb-4">{selectedInfo.desc}</p>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4">
              <div className="p-4 bg-black/40 rounded-xl border border-white/5">
                <span className="text-[10px] font-black uppercase text-slate-500 tracking-widest block mb-2">Caso de Uso Principal</span>
                <p className="text-xs text-slate-300">{selectedInfo.useCase}</p>
              </div>
              <div className="p-4 bg-black/40 rounded-xl border border-white/5">
                <span className="text-[10px] font-black uppercase text-slate-500 tracking-widest block mb-2">Exemplo de Alvo</span>
                <code className="text-xs text-primary">{selectedInfo.example}</code>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Terminal Input */}
      <form onSubmit={handleRun} className="flex flex-col md:flex-row gap-4">
        <select 
          value={tool} 
          onChange={(e) => setTool(e.target.value)}
          className="bg-black/40 border border-white/10 rounded-xl px-4 py-3 text-sm font-medium text-white focus:border-primary/50 focus:outline-none min-w-[200px]"
        >
          {Object.entries(toolsInfo).map(([key, info]) => (
            <option key={key} value={key}>{info.name}</option>
          ))}
        </select>
        
        <div className="flex-1 relative">
          <TerminalSquare size={16} className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500" />
          <input
            type="text"
            value={target}
            onChange={(e) => setTarget(e.target.value)}
            placeholder={`Ex: ${selectedInfo.example}`}
            className="w-full bg-black/40 border border-white/10 rounded-xl pl-12 pr-4 py-3 text-sm text-white focus:border-primary/50 focus:outline-none"
          />
        </div>
        
        <button
          type="submit"
          disabled={loading}
          className="px-8 py-3 bg-primary hover:bg-primary/80 text-primary-foreground rounded-xl font-bold text-sm transition-all flex items-center justify-center gap-2 shadow-[0_0_20px_rgba(var(--primary),0.3)] disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? (
            <div className="w-5 h-5 border-2 border-white/20 border-t-white rounded-full animate-spin"></div>
          ) : (
            <>
              <Play size={16} />
              Executar
            </>
          )}
        </button>
      </form>

      {error && (
        <div className="p-4 bg-red-500/10 border border-red-500/20 rounded-xl flex items-center gap-3 text-red-500 text-sm">
          <AlertTriangle size={16} />
          {error}
        </div>
      )}

      {/* Terminal Output */}
      <div className="cyber-card !p-0 overflow-hidden relative">
        <div className="bg-black border-b border-white/5 p-3 flex items-center gap-2">
          <div className="flex gap-1.5">
            <div className="w-3 h-3 rounded-full bg-red-500/80"></div>
            <div className="w-3 h-3 rounded-full bg-yellow-500/80"></div>
            <div className="w-3 h-3 rounded-full bg-green-500/80"></div>
          </div>
          <span className="text-[10px] font-mono text-slate-500 ml-4 border-l border-white/10 pl-4">root@surfaceguard:~# {tool} {target}</span>
        </div>
        <div className="p-6 h-[400px] overflow-y-auto bg-[#0a0a0a] font-mono text-xs text-green-400 leading-relaxed whitespace-pre-wrap">
          {output || <span className="text-slate-600 opacity-50"># O output da ferramenta aparecerá aqui...</span>}
        </div>
      </div>
    </div>
  );
}
