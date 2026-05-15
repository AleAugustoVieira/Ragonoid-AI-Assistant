# Ragonoid - Assistente Virtual Modular com IA Local

Ragonoid é um assistente virtual desenvolvido em Python com suporte a modelos locais via Ollama + Llama 3.1.

O projeto utiliza arquitetura modular baseada em ferramentas (Tool Calling), permitindo que a IA execute ações reais no computador e interaja com o usuário por voz e texto.

## Funcionalidades

- Conversação com IA local usando Ollama
- Memória de curto prazo (histórico de conversa)
- Reconhecimento de voz
- Resposta por voz
- Controle de volume
- Abertura de programas
- Navegação na internet
- Criação automática de pastas
- Consulta de ativos financeiros
- Monitoramento do sistema
- Pesquisa na Wikipedia
- Controle de energia do computador

## Tecnologias utilizadas

- Python
- Ollama
- Llama 3.1
- OpenAI SDK
- SpeechRecognition
- gTTS
- psutil
- yfinance
- Wikipedia API

## Estrutura do projeto

```text
ragonoid/
│
├── main.py
├── cerebro.py
├── ferramentas.py
├── voz.py
└── requirements.txt
```

## Como executar

Clone o projeto:

```bash
git clone https://github.com/seuusuario/ragonoid.git
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie o Ollama:

```bash
ollama serve
```

Baixe o modelo:

```bash
ollama run llama3.1
```

Execute:

```bash
python main.py
```

## Compatibilidade

Atualmente desenvolvido e testado em Linux (Ubuntu).

Algumas funcionalidades utilizam comandos específicos do Linux, como:

- pactl
- systemctl
- subprocess para aplicativos locais

Adaptações podem ser necessárias para Windows.

## Melhorias futuras

- Interface gráfica
- Memória persistente
- Integração com calendário
- Integração com Spotify
- Mais ferramentas e automações
- Compatibilidade com Windows
