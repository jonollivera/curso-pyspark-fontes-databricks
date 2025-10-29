"""
Script de Demonstração de Web Scraping de Notícias
Como os sites Globo.com e G1 bloqueiam scraping com 403 Forbidden,
este script demonstra como funcionaria o scraping com dados mockados
"""
import json
from datetime import datetime, timedelta
import random
from typing import Dict, List, Any


def gerar_noticias_mockadas() -> List[Dict[str, Any]]:
    """
    Gera notícias mockadas para demonstração
    Simula notícias reais que seriam capturadas do G1
    """

    categorias_noticias = {
        "Política": [
            "Congresso aprova nova lei de incentivo à tecnologia",
            "Presidente anuncia pacote de medidas econômicas",
            "Senado debate reforma tributária nesta quarta-feira",
            "STF retoma julgamento sobre questões ambientais",
            "Ministro da Fazenda apresenta relatório de crescimento do PIB"
        ],
        "Economia": [
            "Dólar fecha em alta e bolsa tem queda de 0,5%",
            "Banco Central anuncia nova taxa Selic",
            "Inflação tem leve queda no último mês, aponta IBGE",
            "Mercado de trabalho mostra sinais de recuperação",
            "Setor de tecnologia cresce 15% no trimestre"
        ],
        "Tecnologia": [
            "Nova versão do Python traz melhorias significativas",
            "Inteligência artificial revoluciona setor de saúde",
            "Startups brasileiras recebem investimentos recordes",
            "5G chega a mais 50 cidades brasileiras",
            "Criptomoedas voltam a subir após período de queda"
        ],
        "Esportes": [
            "Seleção Brasileira convoca jogadores para próximos jogos",
            "Flamengo vence clássico e assume liderança do campeonato",
            "CBF anuncia mudanças no calendário do futebol",
            "Atleta brasileiro conquista medalha em campeonato mundial",
            "Copa do Brasil define semifinalistas"
        ],
        "Saúde": [
            "Ministério da Saúde lança nova campanha de vacinação",
            "Pesquisa brasileira desenvolve novo tratamento para diabetes",
            "OMS alerta sobre aumento de casos de dengue",
            "Hospitais ampliam atendimento em todo o país",
            "Descoberta científica pode revolucionar tratamento de câncer"
        ],
        "Mundo": [
            "Líderes mundiais se reúnem para discutir mudanças climáticas",
            "Conflito internacional entra em nova fase de negociações",
            "Europa anuncia pacote de investimentos em energia renovável",
            "Ásia registra crescimento econômico acima do esperado",
            "ONU debate novas resoluções sobre direitos humanos"
        ]
    }

    noticias = []
    id_noticia = 1

    # Horários de hoje
    horarios = []
    hora_base = 6  # Começar às 6h da manhã
    for i in range(15):
        h = hora_base + (i * 2) // 3
        m = (i * 40) % 60
        horarios.append(f"{h:02d}h{m:02d}")

    for categoria, titulos in categorias_noticias.items():
        for i, titulo in enumerate(titulos):
            # Gerar URL simulada
            titulo_slug = titulo.lower()
            titulo_slug = titulo_slug.replace(' ', '-').replace(',', '')
            titulo_slug = ''.join(c for c in titulo_slug if c.isalnum() or c == '-')

            url = f"https://g1.globo.com/{categoria.lower()}/{datetime.now().strftime('%Y/%m/%d')}/{titulo_slug}-{id_noticia}.html"

            horario_idx = (id_noticia - 1) % len(horarios)

            noticia = {
                'id': id_noticia,
                'titulo': titulo,
                'categoria': f"G1 - {categoria}",
                'link': url,
                'horario': horarios[horario_idx],
                'data': datetime.now().strftime("%Y-%m-%d"),
                'resumo': f"Leia mais sobre: {titulo}..."
            }

            noticias.append(noticia)
            id_noticia += 1

    # Embaralhar para parecer mais real
    random.shuffle(noticias)

    return noticias


def exibir_noticias_formatado(dados: Dict[str, Any]):
    """Exibe notícias de forma formatada"""
    print("\n" + "=" * 100)
    print("  NOTÍCIAS DO G1 (DEMO COM DADOS MOCKADOS)")
    print("=" * 100 + "\n")

    print(f"⚠️  AVISO: Os sites Globo.com e G1 bloqueiam scraping com proteção 403")
    print(f"⚠️  Este é um exemplo com dados mockados para demonstrar o funcionamento\n")

    print(f"📅 Data da coleta: {dados.get('data_coleta', 'N/A')}")
    print(f"📊 Total de notícias: {dados.get('total_noticias', 0)}")

    noticias = dados.get('noticias', [])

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

        for j, noticia in enumerate(lista_noticias, 1):
            print(f"  [{j}] {noticia['titulo']}")
            print(f"      🕐 {noticia['horario']} | 📅 {noticia['data']}")
            print(f"      🔗 {noticia['link']}")
            if noticia.get('resumo'):
                print(f"      📝 {noticia['resumo']}")
            print()


def gerar_relatorio_resumido(dados: Dict[str, Any]):
    """Gera um relatório resumido das notícias"""
    noticias = dados.get('noticias', [])

    if not noticias:
        return

    # Contar por categoria
    categorias = {}
    horarios_distribuicao = {}

    for noticia in noticias:
        cat = noticia['categoria']
        categorias[cat] = categorias.get(cat, 0) + 1

        hora = noticia.get('horario', '').split('h')[0] if noticia.get('horario') else 'N/A'
        horarios_distribuicao[hora] = horarios_distribuicao.get(hora, 0) + 1

    print("\n" + "=" * 100)
    print("  RESUMO DA COLETA")
    print("=" * 100 + "\n")

    print(f"Total de notícias coletadas: {len(noticias)}")

    print(f"\n📊 Distribuição por categoria:")
    for categoria, qtd in sorted(categorias.items(), key=lambda x: x[1], reverse=True):
        barra = "█" * min(qtd, 50)
        porcentagem = (qtd / len(noticias)) * 100
        print(f"  {categoria:<25} : {qtd:>3} ({porcentagem:>5.1f}%) {barra}")

    print(f"\n⏰ Distribuição por horário:")
    for hora, qtd in sorted(horarios_distribuicao.items()):
        if hora != 'N/A':
            barra = "▓" * qtd
            print(f"  {hora:>2}h : {barra} ({qtd})")

    # Estatísticas
    com_horario = sum(1 for n in noticias if n.get('horario'))
    com_resumo = sum(1 for n in noticias if n.get('resumo'))

    print(f"\n📈 Estatísticas:")
    print(f"  Notícias com horário   : {com_horario}/{len(noticias)} ({(com_horario/len(noticias)*100):.1f}%)")
    print(f"  Notícias com resumo    : {com_resumo}/{len(noticias)} ({(com_resumo/len(noticias)*100):.1f}%)")
    print(f"  Categorias encontradas : {len(categorias)}")


def salvar_noticias_json(dados: Dict, arquivo: str):
    """Salva notícias em arquivo JSON"""
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Notícias salvas em: {arquivo}")


def main():
    """Função principal"""
    print("\n" + "*" * 100)
    print("*" + " " * 98 + "*")
    print("*" + " " * 25 + "WEB SCRAPING - DEMONSTRAÇÃO COM DADOS MOCKADOS" + " " * 27 + "*")
    print("*" + " " * 98 + "*")
    print("*" * 100)

    print("\n" + "⚠" * 50)
    print("\n🚫 OBSERVAÇÃO IMPORTANTE:")
    print("   Os sites Globo.com e G1 possuem proteção anti-scraping que bloqueia")
    print("   requisições automáticas com erro 403 Forbidden (Access Denied).")
    print("\n💡 SOLUÇÕES ALTERNATIVAS:")
    print("   1. Usar APIs oficiais (quando disponíveis)")
    print("   2. Usar serviços de proxy/scraping profissionais")
    print("   3. Usar Selenium com navegador real")
    print("   4. Usar feeds RSS oficiais")
    print("\n📚 Este script demonstra como seria o scraping com dados mockados.")
    print("\n" + "⚠" * 50)

    # Gerar notícias mockadas
    print("\n📰 Gerando notícias mockadas para demonstração...")
    noticias = gerar_noticias_mockadas()

    dados = {
        "tipo": "demo_mockado",
        "motivo": "Sites Globo bloqueiam scraping com 403 Forbidden",
        "data_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_noticias": len(noticias),
        "noticias": noticias
    }

    # Exibir notícias
    exibir_noticias_formatado(dados)

    # Gerar relatório
    gerar_relatorio_resumido(dados)

    # Salvar em JSON
    salvar_noticias_json(dados, "noticias_demo.json")

    print("\n" + "=" * 100)
    print("  CÓDIGO DE EXEMPLO - COMO SERIA O SCRAPING REAL")
    print("=" * 100 + "\n")

    exemplo_codigo = '''
# Exemplo de como seria o código para scraping real (se não houvesse bloqueio):

import requests
from bs4 import BeautifulSoup

def scrape_g1_real():
    url = "https://g1.globo.com"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    # Buscar notícias por seletores CSS
    noticias = soup.select('.feed-post-link')  # Exemplo de seletor

    for noticia in noticias:
        titulo = noticia.get_text(strip=True)
        link = noticia.get('href')
        print(f"{titulo}: {link}")
'''

    print(exemplo_codigo)

    print("\n" + "*" * 100)
    print("*" + " " * 98 + "*")
    print("*" + " " * 45 + "✓ CONCLUÍDO" + " " * 44 + "*")
    print("*" + " " * 98 + "*")
    print("*" * 100 + "\n")


if __name__ == "__main__":
    main()
