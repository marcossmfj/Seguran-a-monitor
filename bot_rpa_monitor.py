import pyautogui
import time
import webbrowser
import random

def start_bot():
    print("==================================================")
    print("🤖 INICIANDO BOT RPA DE MONITORAMENTO DE TELA 🤖")
    print("==================================================\n")
    
    # Desativa a parada de emergência para o teste fluir, ou deixa ligada (melhor ligada como False no caso do teste)
    pyautogui.FAILSAFE = False
    
    print("[*] Abrindo o Dashboard do SurfaceGuard AI no navegador padrão...")
    webbrowser.open('http://localhost:3000')
    
    print("[*] Aguardando o carregamento da página (5 segundos)...")
    time.sleep(5)

    # Coleta a resolução do monitor atual
    screen_width, screen_height = pyautogui.size()
    print(f"[*] Resolução da tela detectada: {screen_width}x{screen_height}")

    print("\n[*] 👀 Iniciando varredura visual (movimentando cursor)...")
    
    # Simulando 10 movimentos de "análise" na tela
    for i in range(1, 11):
        # Gera uma coordenada aleatória na tela (evitando as bordas extremas)
        x = random.randint(100, screen_width - 100)
        y = random.randint(100, screen_height - 100)
        
        print(f"   -> [Analisando] Movendo para o quadrante X:{x} Y:{y}...")
        
        # Move o mouse de forma "humana" usando a curva easeInOutQuad
        pyautogui.moveTo(x, y, duration=1.5, tween=pyautogui.easeInOutQuad)
        time.sleep(0.5)
        
        # Simula rolagem para ler conteúdo mais abaixo
        if i % 3 == 0:
            print("   -> [Ação] Rolando a página para ler conteúdo abaixo...")
            pyautogui.scroll(-600)  # Rola para baixo
            time.sleep(2)
            pyautogui.scroll(300)   # Rola um pouco para cima
            time.sleep(1)

    print("\n✅ Varredura visual tela por tela concluída com sucesso!")
    print("O bot terminou o seu trabalho. Você pode fechar o navegador.\n")

if __name__ == "__main__":
    start_bot()
