try:
    from weasyprint import HTML
    HAS_WEASYPRINT = True
except Exception:
    HAS_WEASYPRINT = False

import datetime
from typing import List, Any
from app.models.models import Scan, Finding

class ReportGenerator:
    def generate_pdf(self, scan: Scan, findings: List[Finding]) -> bytes:
        stats = {"critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0}
        for f in findings:
            severity = (f.severity or "info").lower()
            if severity in stats: stats[severity] += 1
            else: stats["info"] += 1

        findings_html = ""
        for f in findings:
            findings_html += f"""
            <div class="finding-card">
                <div class="finding-header">
                    <span class="finding-title">{f.title}</span>
                    <span class="finding-severity {(f.severity or 'info').lower()}">{f.severity}</span>
                </div>
                <div class="finding-body">
                    <p><strong>Impacto:</strong> {f.description}</p>
                    <div class="poc-box">
                        <div class="poc-header">PROVA DE CONCEITO (PoC)</div>
                        <pre>{f.poc or "N/A"}</pre>
                    </div>
                </div>
            </div>
            """

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                @page {{ margin: 1cm; background-color: #02040a; }}
                body {{ font-family: 'Helvetica', 'Arial', sans-serif; color: #f8fafc; background-color: #02040a; line-height: 1.4; }}
                .container {{ padding: 20px; border: 1px solid #1e293b; }}
                .header {{ border-bottom: 2px solid #2563eb; padding-bottom: 20px; margin-bottom: 40px; text-align: center; }}
                .logo {{ color: #2563eb; font-size: 28px; font-weight: bold; letter-spacing: -2px; }}
                .report-title {{ font-size: 36px; font-weight: 900; margin-top: 30px; text-transform: uppercase; }}
                .target-info {{ color: #3b82f6; font-size: 18px; margin-top: 10px; }}
                
                .section {{ margin-top: 50px; border-left: 4px solid #2563eb; padding-left: 20px; }}
                .section-title {{ font-size: 20px; font-weight: bold; text-transform: uppercase; color: #2563eb; margin-bottom: 20px; }}
                
                .summary-stats {{ display: block; margin: 30px 0; }}
                .stat-box {{ display: inline-block; width: 20%; padding: 15px; text-align: center; border-radius: 4px; font-weight: bold; margin-right: 5px; }}
                .critical {{ background: #7e22ce; color: white; }}
                .high {{ background: #dc2626; color: white; }}
                .medium {{ background: #ca8a04; color: white; }}
                .low {{ background: #16a34a; color: white; }}
                .info {{ background: #334155; color: white; }}
                
                .finding-card {{ border: 1px solid #1e293b; margin-bottom: 30px; background: #0a0d14; page-break-inside: avoid; }}
                .finding-header {{ background: #1e293b; padding: 10px 20px; }}
                .finding-title {{ font-weight: bold; font-size: 16px; color: #fff; }}
                .finding-severity {{ float: right; font-size: 11px; padding: 2px 10px; border-radius: 20px; text-transform: uppercase; }}
                
                .finding-body {{ padding: 20px; }}
                .poc-box {{ margin-top: 20px; background: #02040a; border: 1px dashed #2563eb; }}
                .poc-header {{ background: #2563eb; color: white; font-size: 10px; padding: 4px 10px; font-weight: bold; }}
                pre {{ padding: 15px; font-size: 11px; color: #22c55e; white-space: pre-wrap; }}
                
                .footer {{ position: fixed; bottom: 0; width: 100%; text-align: center; font-size: 9px; color: #475569; padding-top: 20px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">SURFACEGUARD // OFFENSIVE_RECON</div>
                    <div class="report-title">SECURITY AUDIT REPORT</div>
                    <div class="target-info">TARGET: {scan.target}</div>
                    <div style="font-size: 12px; color: #64748b; margin-top: 10px;">ID: {scan.id} | DATE: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
                </div>

                <div class="section">
                    <div class="section-title">Executive Summary</div>
                    <p>Auditoria ofensiva agressiva concluída. Detectadas <strong>{len(findings)}</strong> vulnerabilidades totais.</p>
                    <div class="summary-stats">
                        <div class="stat-box critical">CRIT: {stats['critical']}</div>
                        <div class="stat-box high">HIGH: {stats['high']}</div>
                        <div class="stat-box medium">MED: {stats['medium']}</div>
                        <div class="stat-box low">LOW: {stats['low']}</div>
                    </div>
                </div>

                <div class="section">
                    <div class="section-title">Technical Findings & PoC</div>
                    {findings_html}
                </div>

                <div class="footer">
                    SURFACEGUARD AI v2.0 - CONFIDENTIAL - GENERATED FOR AUTHORIZED PERSONNEL ONLY
                </div>
            </div>
        </body>
        </html>
        """
        if not HAS_WEASYPRINT:
            return "ERRO CRITICO: WeasyPrint (GTK+) nao instalado no Windows. O PDF precisa do GTK runtime.".encode('utf-8')
            
        return HTML(string=html_content).write_pdf()

report_generator = ReportGenerator()
