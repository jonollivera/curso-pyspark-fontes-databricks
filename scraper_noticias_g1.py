"""
Script de Web Scraping para capturar notícias do G1 (Globo.com)
Captura as notícias do dia com título, link, categoria e horário
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Any
import json
from datetime import datetime
import re
import time


def capturar_noticias_g1(url: str = "https://g1.globo.com") -> Dict[str, Any]:
    """
    Captura notícias do G1

    Args:
        url: URL do G1

    Returns:
        Dicionário com informações da página e notícias capturadas
    """
    # Session para manter cookies e conexão
    session = requests.Session()

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Cache-Control': 'max-age=0',
        'DNT': '1'
    }

    try:
        print("🔄 Fazendo requisição ao G1...")
        time.sleep(1)  # Delay para parecer mais humano

        response = session.get(url, headers=headers, timeout=20, allow_redirects=True)

        print(f"📊 Status Code: {response.status_code}")
        print(f"📏 Tamanho da resposta: {len(response.content)} bytes")

        if response.status_code != 200:
            # Tentar ver o conteúdo mesmo com erro
            print(f"⚠️ Aviso: Status code não é 200")
            return {
                "erro": f"Status code: {response.status_code}",
                "mensagem": response.text[:500],
                "url": response.url,
                "headers": dict(response.headers)
            }

        print(f"✓ Requisição bem-sucedida!")

        soup = BeautifulSoup(response.content, 'html.parser')

        # Salvar HTML para debug
        with open('g1_page.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())
        print("✓ HTML salvo em g1_page.html para análise")

        noticias = []

        # Estratégia 1: Buscar por elementos comuns de notícias
        # O G1 usa classes específicas para notícias

        # Buscar bastidores (manchetes principais)
        bastidores = soup.find_all(['h2', 'h3', 'h4', 'div'], class_=re.compile(r'.*title.*|.*headline.*|.*manchete.*', re.I))

        for elem in bastidores:
            link_elem = elem.find('a', href=True) if elem.name != 'a' else elem if elem.get('href') else None

            if not link_elem and elem.name in ['h2', 'h3', 'h4', 'div']:
                link_elem = elem.find_parent('a', href=True)

            if not link_elem:
                continue

            href = link_elem.get('href', '')
            titulo = link_elem.get_text(strip=True) or elem.get_text(strip=True)

            if not titulo or len(titulo) < 10:
                continue

            # Normalizar URL
            if href.startswith('/'):
                href = 'https://g1.globo.com' + href
            elif not href.startswith('http'):
                continue

            if 'g1.globo.com' not in href:
                continue

            noticias.append({
                'titulo': titulo,
                'link': href,
                'categoria': 'G1',
                'horario': None
            })

        # Estratégia 2: Buscar todos os links com texto significativo
        if len(noticias) < 10:
            print("🔍 Procurando mais notícias com estratégia alternativa...")

            todos_links = soup.find_all('a', href=True)
            urls_processadas = set()

            for link in todos_links:
                href = link.get('href', '')
                titulo = link.get_text(strip=True)

                if not titulo or len(titulo) < 20:
                    continue

                # Normalizar URL
                if href.startswith('/'):
                    href = 'https://g1.globo.com' + href
                elif not href.startswith('http'):
                    continue

                if 'g1.globo.com' not in href:
                    continue

                # Evitar duplicatas
                if href in urls_processadas:
                    continue

                # Filtrar URLs que parecem ser notícias
                if not any(x in href for x in ['/noticia/', '/news/', '202']):
                    continue

                urls_processadas.add(href)

                # Tentar extrair categoria da URL
                categoria = 'G1'
                if '/economia/' in href:
                    categoria = 'G1 - Economia'
                elif '/politica/' in href:
                    categoria = 'G1 - Política'
                elif '/mundo/' in href:
                    categoria = 'G1 - Mundo'
                elif '/tecnologia/' in href or '/tech/' in href:
                    categoria = 'G1 - Tecnologia'
                elif '/esporte/' in href or '/futebol/' in href:
                    categoria = 'G1 - Esportes'
                elif '/saude/' in href:
                    categoria = 'G1 - Saúde'

                # Tentar encontrar horário
                horario = None
                parent = link.parent
                if parent:
                    texto_parent = parent.get_text()
                    match_horario = re.search(r'\b(\d{1,2}h\d{2}|\d{1,2}:\d{2})\b', texto_parent)
                    if match_horario:
                        horario = match_horario.group(1)

                noticias.append({
                    'titulo': titulo,
                    'link': href,
                    'categoria': categoria,
                    'horario': horario
                })

        # Remover duplicatas baseado no link
        noticias_unicas = []
        links_vistos = set()

        for noticia in noticias:
            if noticia['link'] not in links_vistos:
                links_vistos.add(noticia['link'])
                noticias_unicas.append(noticia)

        # Limitar a 50 notícias
        noticias_unicas = noticias_unicas[:50]

        return {
            "url": url,
            "url_final": response.url,
            "status_code": response.status_code,
            "data_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_noticias": len(noticias_unicas),
            "noticias": noticias_unicas,
            "metodo_captura": "BeautifulSoup com múltiplas estratégias"
        }

    except requests.exceptions.RequestException as e:
        return {"erro": f"Erro na requisição: {str(e)}"}
    except Exception as e:
        return {"erro": f"Erro ao processar: {str(e)}"}


def exibir_noticias_formatado(dados: Dict[str, Any]):
    """Exibe notícias de forma formatada"""
    print("\n" + "=" * 100)
    print("  NOTÍCIAS DO G1")
    print("=" * 100 + "\n")

    if "erro" in dados:
        print(f"❌ Erro: {dados['erro']}")
        if "mensagem" in dados:
            print(f"\nMensagem (preview):")
            print(dados['mensagem'][:300])
        if "headers" in dados:
            print(f"\nHeaders da resposta:")
            for k, v in list(dados.get('headers', {}).items())[:5]:
                print(f"  {k}: {v}")
        return

    print(f"📅 Data da coleta: {dados.get('data_coleta', 'N/A')}")
    print(f"📊 Total de notícias: {dados.get('total_noticias', 0)}")
    print(f"🔗 URL: {dados.get('url', 'N/A')}")
    print(f"🔗 URL Final: {dados.get('url_final', 'N/A')}")

    noticias = dados.get('noticias', [])

    if not noticias:
        print("\n❌ Nenhuma notícia encontrada.")
        return

    # Agrupar por categoria
    por_categoria = {}
    for noticia in noticias:
        categoria = noticia['categoria']
        if categoria not in por_categoria:
            por_categoria[categoria] = []
        por_categoria[categoria].append(noticia)

    print("\n" + "-" * 100)
    print("NOTÍCIAS POR CATEGORIA:")
    print("-" * 100 + "\n")

    for categoria, lista_noticias in sorted(por_categoria.items()):
        print(f"\n{'='*100}")
        print(f"📂 {categoria.upper()} ({len(lista_noticias)} notícias)")
        print(f"{'='*100}\n")

        for j, noticia in enumerate(lista_noticias[:10], 1):  # Limitar exibição a 10 por categoria
            horario_str = f"🕐 {noticia['horario']}" if noticia.get('horario') else ""
            print(f"  [{j}] {noticia['titulo'][:80]}")
            if horario_str:
                print(f"      {horario_str}")
            print(f"      🔗 {noticia['link']}")
            print()

        if len(lista_noticias) > 10:
            print(f"      ... e mais {len(lista_noticias) - 10} notícias\n")


def salvar_noticias_json(dados: Dict, arquivo: str):
    """Salva notícias em arquivo JSON"""
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Notícias salvas em: {arquivo}")


def gerar_relatorio_resumido(dados: Dict[str, Any]):
    """Gera um relatório resumido das notícias"""
    if "erro" in dados:
        return

    noticias = dados.get('noticias', [])

    if not noticias:
        return

    # Contar por categoria
    categorias = {}
    for noticia in noticias:
        cat = noticia['categoria']
        categorias[cat] = categorias.get(cat, 0) + 1

    print("\n" + "=" * 100)
    print("  RESUMO DA COLETA")
    print("=" * 100 + "\n")

    print(f"Total de notícias coletadas: {len(noticias)}")
    print(f"\nDistribuição por categoria:")
    for categoria, qtd in sorted(categorias.items(), key=lambda x: x[1], reverse=True):
        barra = "█" * min(qtd, 50)
        print(f"  {categoria:<30} : {qtd:>3} {barra}")

    # Notícias com horário
    com_horario = sum(1 for n in noticias if n.get('horario'))
    print(f"\nNotícias com horário identificado: {com_horario}/{len(noticias)}")


def main():
    """Função principal"""
    url = "https://g1.globo.com"

    print("\n" + "*" * 100)
    print("*" + " " * 98 + "*")
    print("*" + " " * 35 + "WEB SCRAPING - G1 - NOTÍCIAS DO DIA" + " " * 30 + "*")
    print("*" + " " * 98 + "*")
    print("*" * 100)

    print(f"\n🌐 Acessando: {url}")

    # Capturar notícias
    print("\n📰 Iniciando captura de notícias...")
    dados = capturar_noticias_g1(url)

    # Exibir notícias
    exibir_noticias_formatado(dados)

    # Gerar relatório
    gerar_relatorio_resumido(dados)

    # Salvar em JSON
    salvar_noticias_json(dados, "noticias_g1.json")

    print("\n" + "*" * 100)
    print("*" + " " * 98 + "*")
    print("*" + " " * 45 + "✓ CONCLUÍDO" + " " * 44 + "*")
    print("*" + " " * 98 + "*")
    print("*" * 100 + "\n")


if __name__ == "__main__":
    main()
