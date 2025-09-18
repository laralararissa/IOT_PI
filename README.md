# Analisador de Dados de Sensores IoT

Este projeto consiste em um script Python que lê dados de sensores de temperatura e umidade de um arquivo `dados.json`, processa essas informações e gera três dashboards visuais para análise, além de exportar os dados tratados para um arquivo CSV.

## Pré-requisitos

Para executar este projeto, você precisará ter o **Python 3.8** (ou superior) instalado em seu sistema.

## Estrutura do Projeto

Para que o script funcione corretamente, a estrutura de arquivos no seu diretório deve ser a seguinte:

```
/seu_projeto/
|-- venv/               (será criada nos passos de instalação)
|-- dados.json
|-- requirements.txt
|-- dashboards.py   
```

## Como Executar (Instalação e Uso)

Siga os passos abaixo para configurar e rodar o projeto de forma isolada e profissional.

### 1. Crie e Ative o Ambiente Virtual (venv)

Primeiro, crie um ambiente virtual na pasta do projeto. Isso isolará as bibliotecas que vamos instalar.

```bash
# Crie o ambiente virtual chamado 'venv'
python -m venv venv
```

Agora, ative o ambiente. O comando muda dependendo do seu sistema operacional:

-   **No Windows (PowerShell/CMD):**
    ```bash
    .\venv\Scripts\activate
    ```
-   **No Linux ou macOS:**
    ```bash
    source venv/bin/activate
    ```

Após ativar, você verá `(venv)` no início da linha do seu terminal.

### 2. Instale as Dependências

Com o ambiente ativado, instale todas as bibliotecas listadas no arquivo `requirements.txt` com um único comando:

```bash
pip install -r requirements.txt
```

### 3. Execute o Script de Análise

Agora que tudo está configurado, execute o script principal:

```bash
python dashboards.py   
```

O terminal exibirá mensagens de progresso e, ao final, confirmará a criação dos arquivos de saída.

### 4. Desativar o Ambiente Virtual (Opcional)

Quando terminar de trabalhar no projeto, você pode desativar o ambiente virtual com o comando:

```bash
deactivate
```

## Saídas do Projeto

Ao executar o script com sucesso, os seguintes arquivos serão gerados no mesmo diretório:

1.  **`dashboard_umidade_detalhado.png`**: Um gráfico de linha mostrando a variação da umidade ao longo do tempo.
2.  **`dashboard_temperatura_detalhado.png`**: Um gráfico de linha mostrando a variação da temperatura ao longo do tempo.
3.  **`dashboard_relacao_temp_umidade.png`**: Um gráfico de dispersão (scatter plot) que mostra a correlação entre temperatura e umidade.
4.  **`dados_processados.csv`**: Uma planilha com os dados de data, umidade e temperatura já limpos, convertidos e prontos para serem usados em outras ferramentas como Excel ou Power BI.
