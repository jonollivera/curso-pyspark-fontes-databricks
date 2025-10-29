"""
Script de Web Scraping para capturar dados de Headers HTTP e HTML
Captura headers da resposta HTTP e elementos do <head> HTML
Versão melhorada com simulação de navegador
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, Any
import json


def capturar_headers_http(url: str) -> Dict[str, Any]:
    """
    Captura os headers HTTP da resposta do servidor

    Args:
        url: URL do site a ser analisado

    Returns:
        Dicionário com os headers HTTP e informações da resposta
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
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)

        return {
            "status_code": response.status_code,
            "status_text": response.reason,
            "url_final": response.url,
            "headers": dict(response.headers),
            "encoding": response.encoding,
            "content_length": len(response.content),
            "content_type": response.headers.get('content-type', 'N/A'),
            "content_preview": response.text[:1000] if len(response.text) < 1000 else response.text[:1000] + "...",
            "redirects": len(response.history),
            "cookies": dict(response.cookies)
        }
    except requests.exceptions.RequestException as e:
        return {"erro": str(e)}


def capturar_headers_html(url: str) -> Dict[str, Any]:
    """
    Captura elementos do <head> do HTML

    Args:
        url: URL do site a ser analisado

    Returns:
        Dicionário com informações do <head>
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
    }

    try:
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        soup = BeautifulSoup(response.content, 'html.parser')
        head = soup.find('head')

        if not head:
            return {"erro": "Tag <head> não encontrada"}

        dados_head = {
            "title": None,
            "meta_tags": [],
            "links": [],
            "scripts": [],
            "styles": []
        }

        # Capturar título
        title_tag = head.find('title')
        if title_tag:
            dados_head["title"] = title_tag.get_text(strip=True)

        # Capturar meta tags
        for meta in head.find_all('meta'):
            meta_info = {}
            for attr in ['name', 'property', 'http-equiv', 'content', 'charset']:
                if meta.get(attr):
                    meta_info[attr] = meta.get(attr)
            if meta_info:
                dados_head["meta_tags"].append(meta_info)

        # Capturar links (CSS, favicon, etc)
        for link in head.find_all('link'):
            link_info = {}
            for attr in ['rel', 'href', 'type', 'sizes']:
                if link.get(attr):
                    link_info[attr] = link.get(attr)
            if link_info:
                dados_head["links"].append(link_info)

        # Capturar scripts
        for script in head.find_all('script'):
            script_info = {}
            if script.get('src'):
                script_info['src'] = script.get('src')
            if script.get('type'):
                script_info['type'] = script.get('type')
            if script.get('async') is not None:
                script_info['async'] = True
            if script.get('defer') is not None:
                script_info['defer'] = True
            if script_info:
                dados_head["scripts"].append(script_info)

        # Capturar styles inline
        for style in head.find_all('style'):
            style_content = style.get_text(strip=True)
            if style_content:
                dados_head["styles"].append({
                    "type": "inline",
                    "length": len(style_content)
                })

        return dados_head

    except requests.exceptions.RequestException as e:
        return {"erro": f"Erro ao fazer requisição: {e}"}
    except Exception as e:
        return {"erro": f"Erro ao processar HTML: {e}"}


def exibir_headers_formatado(dados_resposta: Dict[str, Any]):
    """Exibe headers HTTP de forma formatada"""
    print("\n" + "=" * 80)
    print("  RESPOSTA HTTP")
    print("=" * 80 + "\n")

    if not dados_resposta or "erro" in dados_resposta:
        print(f"Erro: {dados_resposta.get('erro', 'Nenhum dado capturado')}")
        return

    # Informações gerais
    status_code = dados_resposta.get('status_code')
    status_text = dados_resposta.get('status_text')
    status_emoji = "✓" if 200 <= status_code < 300 else "✗" if status_code >= 400 else "→"

    print(f"Status         : {status_emoji} {status_code} {status_text}")
    print(f"URL Final      : {dados_resposta.get('url_final')}")
    print(f"Content-Type   : {dados_resposta.get('content_type')}")
    print(f"Encoding       : {dados_resposta.get('encoding')}")
    print(f"Content Length : {dados_resposta.get('content_length')} bytes")
    print(f"Redirects      : {dados_resposta.get('redirects')}")

    # Cookies
    cookies = dados_resposta.get('cookies', {})
    if cookies:
        print(f"Cookies        : {len(cookies)} encontrado(s)")

    # Headers
    print("\n" + "-" * 80)
    print("HEADERS DA RESPOSTA:")
    print("-" * 80 + "\n")

    headers = dados_resposta.get('headers', {})
    if headers:
        max_key_length = max(len(key) for key in headers.keys())
        for key, value in headers.items():
            print(f"  {key:<{max_key_length}} : {value}")

    # Cookies detalhados
    if cookies:
        print("\n" + "-" * 80)
        print("COOKIES:")
        print("-" * 80 + "\n")
        for name, value in cookies.items():
            print(f"  {name} = {value}")

    # Preview do conteúdo
    print("\n" + "-" * 80)
    print("PREVIEW DO CONTEÚDO:")
    print("-" * 80 + "\n")
    content = dados_resposta.get('content_preview', 'Sem conteúdo')
    print(content)


def exibir_head_formatado(dados_head: Dict[str, Any]):
    """Exibe dados do <head> HTML de forma formatada"""
    print("\n" + "=" * 80)
    print("  DADOS DO <HEAD> HTML")
    print("=" * 80 + "\n")

    if "erro" in dados_head:
        print(f"Erro: {dados_head['erro']}")
        return

    # Título
    print(f"TÍTULO DA PÁGINA:")
    print(f"  {dados_head.get('title', 'Não encontrado')}\n")

    # Meta Tags
    meta_tags = dados_head.get('meta_tags', [])
    print(f"META TAGS ({len(meta_tags)}):")
    if meta_tags:
        for i, meta in enumerate(meta_tags, 1):
            print(f"  [{i}]")
            for key, value in meta.items():
                print(f"      {key}: {value}")
            print()
    else:
        print("  Nenhuma meta tag encontrada\n")

    # Links
    links = dados_head.get('links', [])
    print(f"LINKS ({len(links)}):")
    if links:
        for i, link in enumerate(links, 1):
            print(f"  [{i}]")
            for key, value in link.items():
                if isinstance(value, list):
                    value = ', '.join(value)
                print(f"      {key}: {value}")
            print()
    else:
        print("  Nenhum link encontrado\n")

    # Scripts
    scripts = dados_head.get('scripts', [])
    print(f"SCRIPTS ({len(scripts)}):")
    if scripts:
        for i, script in enumerate(scripts, 1):
            print(f"  [{i}]")
            for key, value in script.items():
                print(f"      {key}: {value}")
            print()
    else:
        print("  Nenhum script encontrado\n")

    # Styles
    styles = dados_head.get('styles', [])
    print(f"STYLES INLINE ({len(styles)}):")
    if styles:
        for i, style in enumerate(styles, 1):
            print(f"  [{i}] Tamanho: {style.get('length', 0)} caracteres")
    else:
        print("  Nenhum style inline encontrado")


def salvar_em_json(dados: Dict, arquivo: str):
    """Salva dados em arquivo JSON"""
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Dados salvos em: {arquivo}")


def main():
    """Função principal"""
    url = "https://tempch4t-d4d27cb026d4.herokuapp.com/login"

    print("\n" + "*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 25 + "WEB SCRAPING - HEADERS" + " " * 28 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80)

    print(f"\n🌐 URL: {url}")

    # Capturar headers HTTP
    print("\n[1/2] Capturando headers HTTP...")
    headers_http = capturar_headers_http(url)
    exibir_headers_formatado(headers_http)

    # Capturar dados do <head> HTML
    print("\n[2/2] Capturando dados do <head> HTML...")
    dados_head = capturar_headers_html(url)
    exibir_head_formatado(dados_head)

    # Salvar resultados em JSON
    resultado_completo = {
        "url": url,
        "resposta_http": headers_http,
        "head_html": dados_head
    }

    salvar_em_json(resultado_completo, "headers_capturados.json")

    print("\n" + "*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 30 + "✓ CONCLUÍDO" + " " * 34 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80 + "\n")


if __name__ == "__main__":
    main()
