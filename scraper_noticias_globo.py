"""
Script de Web Scraping para capturar notícias do Globo.com
Captura as notícias do dia com título, link, categoria e horário
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Any
import json
from datetime import datetime
import re


def capturar_noticias_globo(url: str = "https://www.globo.com") -> Dict[str, Any]:
    """
    Captura notícias da página principal do Globo.com

    Args:
        url: URL do site Globo.com

    Returns:
        Dicionário com informações da página e notícias capturadas
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none'
    }

    try:
        print("Fazendo requisição ao Globo.com...")
        response = requests.get(url, headers=headers, timeout=15)

        if response.status_code != 200:
            return {
                "erro": f"Status code: {response.status_code}",
                "mensagem": response.text[:200]
            }

        print(f"✓ Requisição bem-sucedida! Status: {response.status_code}")
        print(f"✓ Tamanho da resposta: {len(response.content)} bytes")

        soup = BeautifulSoup(response.content, 'html.parser')

        noticias = []

        # Tentar diferentes seletores para capturar notícias
        # O Globo.com usa diferentes estruturas

        # Buscar por links de notícias
        links_noticias = soup.find_all('a', href=True)

        noticias_encontradas = set()  # Para evitar duplicatas

        for link in links_noticias:
            href = link.get('href', '')

            # Filtrar apenas URLs de notícias
            if not href or 'javascript:' in href or '#' == href:
                continue

            # Normalizar URL
            if href.startswith('/'):
                href = url + href
            elif not href.startswith('http'):
                continue

            # Filtrar domínios do Globo
            dominios_validos = ['globo.com', 'g1.globo.com', 'ge.globo.com',
                               'gshow.globo.com', 'oglobo.globo.com']

            if not any(dominio in href for dominio in dominios_validos):
                continue

            # Pegar texto do link
            titulo = link.get_text(strip=True)

            if not titulo or len(titulo) < 10:  # Ignorar títulos muito curtos
                continue

            # Evitar duplicatas
            if href in noticias_encontradas:
                continue

            noticias_encontradas.add(href)

            # Tentar extrair informações adicionais
            noticia = {
                'titulo': titulo,
                'link': href,
                'categoria': 'Não identificada',
                'horario': None
            }

            # Tentar identificar categoria pelo domínio
            if 'g1.globo.com' in href:
                noticia['categoria'] = 'G1 - Notícias'
            elif 'ge.globo.com' in href:
                noticia['categoria'] = 'GE - Esportes'
            elif 'gshow.globo.com' in href:
                noticia['categoria'] = 'Gshow - Entretenimento'
            elif 'oglobo.globo.com' in href:
                noticia['categoria'] = 'O Globo'
            elif 'globoplay.globo.com' in href:
                noticia['categoria'] = 'Globoplay'

            # Tentar encontrar horário no elemento pai
            parent = link.parent
            if parent:
                # Procurar por padrões de horário (HH:MM, HH:MMh, etc)
                texto_parent = parent.get_text()
                match_horario = re.search(r'\b(\d{1,2}h\d{2}|\d{1,2}:\d{2})\b', texto_parent)
                if match_horario:
                    noticia['horario'] = match_horario.group(1)

            noticias.append(noticia)

        # Limitar a 50 notícias mais relevantes
        noticias = noticias[:50]

        return {
            "url": url,
            "status_code": response.status_code,
            "data_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_noticias": len(noticias),
            "noticias": noticias
        }

    except requests.exceptions.RequestException as e:
        return {"erro": f"Erro na requisição: {str(e)}"}
    except Exception as e:
        return {"erro": f"Erro ao processar: {str(e)}"}


def exibir_noticias_formatado(dados: Dict[str, Any]):
    """Exibe notícias de forma formatada"""
    print("\n" + "=" * 100)
    print("  NOTÍCIAS DO GLOBO.COM")
    print("=" * 100 + "\n")

    if "erro" in dados:
        print(f"❌ Erro: {dados['erro']}")
        if "mensagem" in dados:
            print(f"Mensagem: {dados['mensagem']}")
        return

    print(f"📅 Data da coleta: {dados.get('data_coleta', 'N/A')}")
    print(f"📊 Total de notícias: {dados.get('total_noticias', 0)}")
    print(f"🔗 URL: {dados.get('url', 'N/A')}")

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

    for i, (categoria, lista_noticias) in enumerate(por_categoria.items(), 1):
        print(f"\n{'='*100}")
        print(f"📂 {categoria.upper()} ({len(lista_noticias)} notícias)")
        print(f"{'='*100}\n")

        for j, noticia in enumerate(lista_noticias, 1):
            horario_str = f"🕐 {noticia['horario']}" if noticia.get('horario') else ""
            print(f"  [{j}] {noticia['titulo']}")
            if horario_str:
                print(f"      {horario_str}")
            print(f"      🔗 {noticia['link']}")
            print()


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
        barra = "█" * (qtd // 2)
        print(f"  {categoria:<30} : {qtd:>3} {barra}")

    # Notícias com horário
    com_horario = sum(1 for n in noticias if n.get('horario'))
    print(f"\nNotícias com horário identificado: {com_horario}/{len(noticias)}")


def main():
    """Função principal"""
    url = "https://www.globo.com"

    print("\n" + "*" * 100)
    print("*" + " " * 98 + "*")
    print("*" + " " * 30 + "WEB SCRAPING - GLOBO.COM - NOTÍCIAS DO DIA" + " " * 27 + "*")
    print("*" + " " * 98 + "*")
    print("*" * 100)

    print(f"\n🌐 Acessando: {url}")

    # Capturar notícias
    print("\n📰 Capturando notícias...")
    dados = capturar_noticias_globo(url)

    # Exibir notícias
    exibir_noticias_formatado(dados)

    # Gerar relatório
    gerar_relatorio_resumido(dados)

    # Salvar em JSON
    salvar_noticias_json(dados, "noticias_globo.json")

    print("\n" + "*" * 100)
    print("*" + " " * 98 + "*")
    print("*" + " " * 45 + "✓ CONCLUÍDO" + " " * 44 + "*")
    print("*" + " " * 98 + "*")
    print("*" * 100 + "\n")


if __name__ == "__main__":
    main()
