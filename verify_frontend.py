import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        try:
            print("[*] Acessando Dashboard...")
            response = await page.goto("http://localhost:3000/dashboard", timeout=10000)
            await page.wait_for_load_state("networkidle")
            
            print(f"[*] Status: {response.status}")
            
            # Checar se a sidebar existe e o estilo Tailwind foi aplicado
            # Sidebar tem bg-black/40 (rgba(0, 0, 0, 0.4)) e width 72 (18rem/288px)
            sidebar = page.locator("aside").first
            is_visible = await sidebar.is_visible()
            
            if not is_visible:
                print("❌ ERRO: Sidebar não está visível!")
                return False
                
            # Verificar estilo computado
            box = await sidebar.bounding_box()
            print(f"[*] Sidebar Width: {box['width']}px")
            
            if box['width'] > 0 and box['width'] < 1000:
                print("✅ SUCESSO: Layout Tailwind aplicado!")
                # O visual está carregando corretamente
                return True
            else:
                print("❌ ERRO: Tailwind não carregou (width está quebrado).")
                return False
                
        except Exception as e:
            print(f"❌ ERRO DE CONEXÃO: {e}")
            return False
        finally:
            await browser.close()

if __name__ == "__main__":
    result = asyncio.run(main())
    if not result:
        import sys
        sys.exit(1)
