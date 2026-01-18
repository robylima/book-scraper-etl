import requests
from bs4 import BeautifulSoup
import csv
import time
from urllib.parse import urljoin # Essencial para navegar entre páginas

# --- CONFIGURAÇÃO ---
# URL da primeira página
url_inicial = 'http://books.toscrape.com/catalogue/page-1.html'
nome_ficheiro = 'lista_livros_completa.csv'

def extrair_dados_completo():
    """
    Crawler que navega por todas as páginas do site books.toscrape.com,
    extrai dados dos livros e salva em um CSV compatível com Excel.
    """
    
    # Lista para acumular os livros de todas as páginas
    todos_livros = []
    
    # Começamos pela primeira página
    url_atual = url_inicial
    pagina_num = 1
    
    print("--- INICIANDO CRAWLER ---")
    
    # Loop que roda enquanto houver uma próxima página (url_atual não for None)
    while url_atual:
        print(f"Lendo página {pagina_num}...")
        
        try:
            # Faz a requisição ao site
            resposta = requests.get(url_atual)
            
            # Se der erro (ex: página não encontrada), paramos o loop
            if resposta.status_code != 200:
                print(f"Erro ao acessar: {url_atual}")
                break
                
            # Cria o objeto BeautifulSoup
            soup = BeautifulSoup(resposta.text, 'html.parser')
            
            # Encontra todos os livros na página atual
            livros_na_pagina = soup.find_all('article', class_='product_pod')
            
            # Loop pelos livros daquela página específica
            for livro in livros_na_pagina:
                try:
                    # Extração dos dados
                    titulo = livro.h3.a['title']
                    preco = livro.find('p', class_='price_color').text
                    estoque = livro.find('p', class_='instock availability').text.strip()
                    
                    # Adiciona à lista geral
                    todos_livros.append([titulo, preco, estoque])
                except Exception as e:
                    print(f"Erro ao ler um livro: {e}")
                    continue # Pula para o próximo livro se der erro
            
            # --- LÓGICA DE PAGINAÇÃO ---
            # Procura o botão "next" no HTML
            botao_proximo = soup.find('li', class_='next')
            
            if botao_proximo:
                # Pega o link relativo (ex: 'page-2.html')
                link_relativo = botao_proximo.a['href']
                
                # Junta com a URL atual para formar o link completo
                url_atual = urljoin(url_atual, link_relativo)
                
                pagina_num += 1
                # Pausa para não sobrecarregar o servidor
                time.sleep(0.5)
            else:
                # Se não achar o botão, chegamos ao fim
                print("Fim das páginas. Botão 'Next' não encontrado.")
                url_atual = None
                
        except Exception as e:
            print(f"Erro crítico na conexão: {e}")
            break

    # --- SALVAR ARQUIVO ---
    print(f"Salvando {len(todos_livros)} livros no arquivo '{nome_ficheiro}'...")
    
    # 'utf-8-sig' garante que o Excel abra acentos e símbolos corretamente
    with open(nome_ficheiro, mode='w', newline='', encoding='utf-8-sig') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(['Título do Livro', 'Preço', 'Disponibilidade'])
        escritor.writerows(todos_livros)
        
    print("Concluído com sucesso! 🚀")

if __name__ == "__main__":
    extrair_dados_completo()