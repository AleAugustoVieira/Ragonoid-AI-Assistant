import json
import webbrowser
import os
import requests
import psutil
import subprocess
import wikipedia
import urllib.parse
import yfinance as yf
from datetime import datetime

# --- SUAS FUNÇÕES REAIS (PYTHON) ---

def obter_hora_atual():
    "Retorna a data e hora formatada."
    return datetime.now().strftime("%d/%m/%Y às %H:%M")

# --- Playlist Spotify  ---

def abrir_playlist_spotify1():
    "Abrir Spotify na playlist JustRelax"
    webbrowser.open("https://open.spotify.com/playlist/2obGQTQg43R9Fc9iTZRR1h")
    return "Abrindo Playlist JustRelax..."

# Mexer em Pastas

def criar_pastas(nome_da_pasta):
    "Criar uma pasta com um nome expecifico"
    try:
        home_usuario = os.path.expanduser("~")     
        caminho_base = os.path.join(home_usuario, "Meus Arquivos")     
        if not os.path.exists(caminho_base):
            caminho_base = os.path.join(home_usuario, "Projetos")
        caminho_final = os.path.join(caminho_base,nome_da_pasta)
        os.makedirs(caminho_final, exist_ok=True)
        return f"Pasta criada com sucesso em: {caminho_final}"
    except Exception as e:
        return f"Erro ao tentar criar a Pasta!: {e}"
    
def consultar_preco_ativo(ticker):
    "Consulte o preco de qualquer ação ou cripto via Yahoo Finance"
    try:
        ativo = yf.Ticker(ticker)
        info = ativo.fast_info
        preco = info.last_price
        return f"O ativo {ticker} está valendo {preco:.2f}"
    except Exception as e:
        return f"Erro ao consultar {ticker}. Tente usar o código correto (Ex: PETR4, BTC-USD): {e}"
    
def monitorar_sistema():
    "Como está a saúde do meu Computador"
    try:
        uso_cpu = psutil.cpu_percent(interval=1)
        memoria = psutil.virtual_memory()
        uso_ram = memoria.percent
        status = "Normal"
        if uso_cpu > 80 or uso_ram > 85:
            status = "CRITICO!! Seu PC está sofrendo."
        return f"Diagnóstico do Sistema:\n- CPU: {uso_cpu}%\n- RAM: {uso_ram}%\n- Status: {status}"
    except Exception as e:
        return f"Erro ao tentar ler o Hardware: {e}"
    
def controlar_volume(nivel):
    "Definir volume do Linux (0 a 100)"
    try:
        nivel = int(nivel)
        if nivel > 100: nivel = 100
        if nivel < 0: nivel = 0
        try:
            subprocess.run(
                ["pactl","set-sink-volume", "@DEFAULT_SINK@", f"{nivel}%"],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE
            )
            return f"Volume ajustado para {nivel}%"
        except subprocess.CalledProcessError as e:
            return f"Erro ao execultar comando de Áudio {e}"
    except Exception as e:
        return f"Erro CRÍTICO no volume {e}"
    
def abrir_programa(nome_software):
    "Abre programas comuns do Linux usando subprocess.Popen"
    try:
        nome = nome_software.lower().strip()

        mapa_programas = {
            "calculadora": "gnome-calculator",
            "navegador": "firefox",
            "firefox": "firefox",
            "chrome": "google-chrome",
            "vs code": "code",
            "vscode": "code",
            "editor": "gedit",
            "arquivos": "nautilus", # O explorador de arquivos do Ubuntu
            "spotify": "spotify"
        }
        
        comando = mapa_programas.get(nome, nome)
        subprocess.Popen([comando])
        
        return f"Iniciando {nome}..."
        
    except FileNotFoundError:
        return f"Erro: Não encontrei o programa '{nome}' instalado no sistema."
    except Exception as e:
        return f"Erro ao tentar abrir {nome}: {e}"

def navegar_internet(nome_site, busca=None):
    "Abre um site. Se tiver 'busca', pesquisa dentro dele. Se não, abre a página inicial."
    try:
        nome = nome_site.lower().strip()

        urls_home = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com",
            "stackoverflow": "https://stackoverflow.com",
            "wikipedia": "https://pt.wikipedia.org",
            "amazon": "https://www.amazon.com.br",
            "mercadolivre": "https://www.mercadolivre.com.br"
        }

        urls_busca = {
            "youtube": "https://www.youtube.com/results?search_query={}",
            "google": "https://www.google.com/search?q={}",
            "github": "https://github.com/search?q={}",
            "stackoverflow": "https://stackoverflow.com/search?q={}",
            "wikipedia": "https://pt.wikipedia.org/w/index.php?search={}",
            "amazon": "https://www.amazon.com.br/s?k={}",
            "mercadolivre": "https://lista.mercadolivre.com.br/{}"
        }

        if busca:
            termo_seguro = urllib.parse.quote_plus(busca)
            
            modelo = urls_busca.get(nome)
            if modelo:
                url_final = modelo.format(termo_seguro)
            else:
                return f"Não sei pesquisar no {nome}, mas vou abrir a home."
                
            mensagem = f"Pesquisando '{busca}' no {nome}..."
        else:
            url_final = urls_home.get(nome, f"https://www.{nome}.com")
            mensagem = f"Abrindo {nome}..."
        try:
            subprocess.Popen(["brave-browser", url_final])
        except FileNotFoundError:
            try:
                subprocess.Popen(["brave", url_final])
            except:
                webbrowser.open(url_final)
        return mensagem

    except Exception as e:
        return f"Erro na navegação: {e}"
    
def controle_energia(acao):
    "Desliga ou Reinicia o computador"
    try:
        acao = acao.lower()
        
        if "reiniciar" in acao:
            subprocess.run(["systemctl", "reboot"])
            return " Reiniciando o sistema agora..."
            
        elif "cancelar" in acao:
            subprocess.run(["shutdown", "-c"])
            return " Desligamento cancelado com sucesso."
            
        else:
            subprocess.run(["systemctl", "poweroff"])
            return " Iniciando sequência de desligamento..."
            
    except Exception as e:
        return f"Erro ao tentar {acao}: {e}"

def pesquisar_wikipedia(query):
    "Fazer pesquisas na wikipedia e retornar o resumo"
    try:
        wikipedia.set_lang("pt")
        resultado = wikipedia.summary(query, sentences=2)
        return f"Segundo a Wikipedia: {resultado}"
    except wikipedia.exceptions.DisambiguationError as e:
        return f"A pesquisa foi muito vaga. Tente ser mais expecífico. Opções: {e.options[:3]}"
    except wikipedia.exceptions.PageError:
        return "Não encontrei nenhuma página na Wikipedia com esse nome exato"
    except Exception as e:
        return f"Erro ao conectar com a Wikipedia: {e}"
    
# --- O REGISTRO (O MAPA PARA A IA) ---

# 1. Dicionário que liga o "Nome da IA" à "Função Real"
# Isso evita aqueles IFs gigantes no main
FUNCOES_REAIS = {
    "obter_hora_atual": obter_hora_atual,
    "abrir_playlist_JustRelax": abrir_playlist_spotify1,
    "criar_pasta_com_nome_expecifico": criar_pastas,
    "consultar_preco_ativo": consultar_preco_ativo,
    "consultar_sistema_pc": monitorar_sistema,
    "ajustar_volume": controlar_volume,
    "abrir_programa_pc": abrir_programa,
    "controlar_energia_pc": controle_energia,
    "pesquisar_wikipedia": pesquisar_wikipedia,
    "navegar_internet": navegar_internet
}

# 2. Definição JSON para o GPT entender o que existe
DEFINICOES_PARA_IA = [
    {
        "type": "function",
        "function": {
            "name": "obter_hora_atual",
            "description": "Obtém a data e hora atual do sistema",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        }
    }, 
    {
        "type": "function",
        "function": {
            "name": "abrir_playlist_JustRelax",
            "description": "Abrir Spotify na playlist JustRelax",
            "parameters":  {
                "type": "object",
                "properties": {},
                "required": [],
            },
        }
    },
    {
     "type": "function",
        "function": {
            "name": "criar_pasta_com_nome_expecifico",
            "description": "Criar uma pasta com um nome expecifico",
            "parameters":  {
                "type": "object",
                "properties": {
                    "nome_da_pasta": {
                        "type": "string",
                        "description": "O nome da pasta  deve ter (ex: Física 3, Projetos, Fotos)"
                        }
                    },
                "required": ["nome_da_pasta"],
            },   
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_preco_ativo",
            "description": "Consulte o preco de qualquer ativo",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "O codigo do ativo no Yahoo Finance. IMPORTANTE: Para ações brasileiras, adicione '.SA' (ex: PETR4.SA). Para americanas, use o codigo normal (ex: KO, AAPL). Para Cripto, use o par (ex: BTC-USD)."
                        }
                    },
                "required": ["ticker"],
            },
        }     
    }, 
    {
        "type": "function",
        "function": {
            "name": "consultar_sistema_pc",
            "description": "Consulta a saude do meu computador",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "ajustar_volume",
            "description": "Ajusta o volume do som do computador",
            "parameters": {
                "type": "object",
                "properties": {
                    "nivel": {
                        "type": "integer",
                        "description": "O nivel do volume desejado de 0 a 100 (Ex: 50 para metade, 0 para mudo, 100 para maximo)"
                    }
                },
                "required": ["nivel"],
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "abrir_programa_pc",
            "description": "Abre um programa ou aplicativo instalado no computador",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome_software": {
                        "type": "string",
                        "description": "O nome do programa (ex: calculadora, vs code, navegador, spotify)"
                    }
                },
                "required": ["nome_software"],
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "controlar_energia_pc",
            "description": "Desliga, Reinicia ou Cancela o desligamento do computador",
            "parameters": {
                "type": "object",
                "properties": {
                    "acao": {
                        "type": "string",
                        "description": "A ação desejada: 'desligar', 'reiniciar' ou 'cancelar'"
                    }
                },
                "required": ["acao"],
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "pesquisar_wikipedia",
            "description": "Pesquisa fatos, pessoas, eventos históricos ou conceitos técnicos na Wikipedia",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "O termo a ser pesquisado (ex: Albert Einstein, Segunda Guerra Mundial, Python, Lei de Ohm)"
                    }
                },
                "required": ["query"],
            },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "navegar_internet",
            "description": "Abre um site ou faz uma pesquisa direta nele (ex: YouTube, Google, Amazon)",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome_site": {
                        "type": "string",
                        "description": "Nome do site (ex: youtube, google, github)"
                    },
                    "busca": {
                        "type": "string",
                        "description": "O termo para pesquisar (OPCIONAL). Ex: 'python tutorial', 'placa rtx 4060'"
                    }
                },
                "required": ["nome_site"]
            }
        }
    }
]