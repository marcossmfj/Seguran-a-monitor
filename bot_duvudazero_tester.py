from playwright.sync_api import sync_playwright
import datetime
import json

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    
    errors = []
    
    # Monitorar o console do navegador
    page.on("console", lambda msg: errors.append(f"Console {msg.type}: {msg.text}") if msg.type == "error" else None)
    # Monitorar erros de exceção não tratadas (Uncaught Exceptions) no JS
    page.on("pageerror", lambda exception: errors.append(f"Uncaught Exception: {exception}"))
    # Monitorar falhas em requisições de rede (ex: 404, 500)
    page.on("response", lambda response: errors.append(f"Erro de Rede [{response.status}]: Falha ao carregar {response.url}") if response.status >= 400 else None)

    url = "https://duvudazero.com.br"
    print(f"[*] Iniciando bateria de testes no alvo: {url}")
    
    try:
        print("[*] Acessando a página...")
        response = page.goto(url, wait_until="networkidle", timeout=60000)
        print(f"[*] Status de carregamento da página base: {response.status if response else 'Desconhecido'}")
        
        # Testando interações e mapeando elementos
        links = page.query_selector_all("a")
        buttons = page.query_selector_all("button")
        print(f"[*] Mapeamento: Encontrados {len(links)} links e {len(buttons)} botões.")
        
        print("[*] Aguardando estabilização dos scripts assíncronos...")
        page.wait_for_timeout(5000)
        
    except Exception as e:
        errors.append(f"Erro crítico ao tentar acessar ou interagir com {url}: {e}")

    # Gerar Relatório
    report_name = f"relatorio_auditoria_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(report_name, "w", encoding="utf-8") as f:
        f.write(f"=== RELATÓRIO DE AUDITORIA E ERROS AUTOMATIZADO ===\n")
        f.write(f"Alvo: {url}\n")
        f.write(f"Data da Execução: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("--- RESULTADOS DO MONITORAMENTO (CONSOLE E REDE) ---\n")
        
        if errors:
            f.write(f"⚠️ Atenção! Foram encontrados {len(errors)} erros na aplicação.\n\n")
            for err in errors:
                f.write(f"- {err}\n")
                
            f.write("\n--- DIAGNÓSTICO E SUGESTÕES DE CORREÇÃO ---\n")
            f.write("Com base nos erros capturados acima, aqui estão os passos recomendados para correção:\n")
            
            # Análise básica para gerar sugestões
            if any("404" in err for err in errors):
                f.write("- Erros 404: Verifique se as imagens, fontes ou APIs que estão tentando ser carregadas realmente existem no servidor e se os caminhos estão corretos.\n")
            if any("Uncaught Exception" in err for err in errors):
                f.write("- Uncaught Exception: Há erros de sintaxe ou lógica no JavaScript do frontend. Abra o DevTools do navegador (F12) no site, vá em Console e localize a linha exata do erro no seu código fonte.\n")
            if any("500" in err for err in errors):
                f.write("- Erros 500: O servidor (backend) do site falhou ao processar alguma requisição. Verifique os logs do servidor backend do duvudazero.com.br.\n")
                
            f.write("- Resolução Geral: Teste a função que causou o erro isoladamente. Se for um problema em um botão que não faz nada, veja se o `onClick` está vinculado corretamente a uma função que não lança exceção.\n")
        else:
            f.write("✅ Excelente! Nenhum erro de console, de requisição ou exceção não tratada foi encontrado no fluxo principal. A aplicação parece estar estável e sem erros visíveis na inicialização.\n")
            
    print(f"[*] Testes concluídos com sucesso. Relatório salvo em: {report_name}")
    browser.close()

if __name__ == "__main__":
    with sync_playwright() as playwright:
        run(playwright)
