# 📚 Book Scraper ETL - Extração de Dados de E-commerce

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)

## 📋 Sobre o Projeto

Este projeto é uma solução de **Engenharia de Dados** focada na extração automatizada (Web Scraping) de informações de produtos de e-commerce.

O script simula um processo de **ETL (Extract, Transform, Load)**:
1.  **Extract:** Conecta-se ao site alvo e baixa o HTML bruto.
2.  **Transform:** Analisa a estrutura DOM, limpa strings e organiza os dados relevantes (Título, Preço, Estoque).
3.  **Load:** Estrutura e salva as informações em um arquivo CSV, pronto para análise em ferramentas como Excel, Power BI ou Pandas.

Este tipo de automação é essencial para estratégias de **Pricing**, **Análise da Concorrência** e **SEO**, áreas onde a velocidade da informação define a liderança de mercado.

## 🚀 Funcionalidades

* **Requisições HTTP Robustas:** Tratamento de erros de conexão para garantir a estabilidade do script.
* **Parsing de HTML:** Uso da biblioteca `BeautifulSoup4` para navegação precisa na árvore DOM.
* **Limpeza de Dados:** Tratamento de strings para remover caracteres indesejados e espaços em branco.
* **Exportação Estruturada:** Geração automática de arquivos `.csv` com codificação UTF-8 (compatível com Excel).

## 🛠️ Tecnologias Utilizadas

* **Python 3:** Linguagem principal.
* **Requests:** Para gerenciamento de requisições HTTP.
* **BeautifulSoup4:** Para extração de dados HTML.
* **CSV (Built-in):** Para persistência dos dados.

## 📦 Como Executar

### Pré-requisitos
Certifique-se de ter o Python instalado.

### Passo a Passo

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/robylima/book-scraper-etl.git](https://github.com/robylima/book-scraper-etl.git)
    cd book-scraper-etl
    ```

2.  **Crie e ative o ambiente virtual (Recomendado):**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # Linux/Mac
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o scraper:**
    ```bash
    python scraper_livros.py
    ```

5.  **Verifique o resultado:**
    Um arquivo `lista_livros.csv` será gerado na raiz do projeto.

## 📊 Exemplo de Saída (Dataset)

O arquivo CSV gerado terá a seguinte estrutura:

| Título do Livro | Preço | Disponibilidade |
| :--- | :--- | :--- |
| A Light in the Attic | £51.77 | In stock |
| Tipping the Velvet | £53.74 | In stock |
| Soumission | £50.10 | In stock |

## 📈 Contexto de Negócio e Próximos Passos

Como profissional com background em **E-commerce e SEO**, desenvolvi esta ferramenta visando a aplicabilidade real:
* **Monitoramento de Preços:** Identificar flutuações de mercado.
* **Disponibilidade de Estoque:** Análise de ruptura de estoque da concorrência.

**Melhorias Futuras:**
* Implementar paginação (percorrer todas as páginas do site).
* Adicionar integração com Banco de Dados (SQL/NoSQL).
* Criar um dashboard simples com Streamlit ou Power BI para visualizar os preços médios.

## 📞 Contato

**Robson Lima**
* **LinkedIn:** [linkedin.com/in/roby-lima](https://www.linkedin.com/in/roby-lima)
* **Portfólio:** [www.robylima.com.br](http://www.robylima.com.br)
* **E-mail:** contato@robylima.com.br

---
Desenvolvido com foco em Data Science e Automação.