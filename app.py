import flet as ft
import json
from cerebro import pensar
from ferramentas import FUNCOES_REAIS, DEFINICOES_PARA_IA
from voz import falar
from ouvidos import ouvir_microfone

def main(page: ft.Page):
    # 1. Configuração da Janela
    page.title = "Ragonoid Interface"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 400
    page.window.height = 700
    
    historico = [{
        "role": "system", 
        "content": """Você é o Ragonoid, uma IA integrada a um computador Linux/Windows. 
        SUA MISSÃO PRINCIPAL É EXECUTAR COMANDOS.
        Sempre que o usuário pedir para abrir sites, programas, ajustar volume ou pesquisar, 
        NÃO responda com texto explicativo. USE IMEDIATAMENTE AS FERRAMENTAS (Functions) disponíveis.
        Se o usuário disser 'Abra o YouTube', chame a função navegar_internet imediatamente."""
    }]

    # 2. Elementos da Tela
    chat_box = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
    campo_texto = ft.TextField(hint_text="Digite ou fale...", expand=True, autofocus=True)

    def clique_microfone(e):
        campo_texto.hint_text = "🎤 Ouvindo... Fale agora!"
        campo_texto.disabled = True
        page.update()
        
        texto_ouvido = ouvir_microfone()
        
        campo_texto.disabled = False
        campo_texto.hint_text = "Digite seu comando..."
        
        if texto_ouvido:
            campo_texto.value = texto_ouvido
            # Opcional: enviar_mensagem(None) para envio automático
        else:
            campo_texto.hint_text = "Não entendi. Tente de novo."
            
        page.update()

    def enviar_mensagem(e):
        texto_usuario = campo_texto.value
        if not texto_usuario:
            return

        campo_texto.value = ""
        chat_box.controls.append(ft.Text(f"👤 Você: {texto_usuario}", color="green"))
        page.update()

        historico.append({"role": "user", "content": texto_usuario})

        # Processamento da IA
        # Colocamos um aviso visual para o usuário saber que a IA está pensando
        chat_box.controls.append(ft.Text("🧠 Pensando...", italic=True, size=12, color="grey"))
        page.update()
        
        mensagem_ia = pensar(historico, DEFINICOES_PARA_IA)
        
        # Removemos o aviso de "Pensando..." (remove o último item)
        chat_box.controls.pop()

        if mensagem_ia.tool_calls:
            # --- Salvar como dicionário, não objeto ---
            historico.append({
                "role": "assistant",
                "content": mensagem_ia.content,
                "tool_calls": mensagem_ia.tool_calls
            })
            # ---------------------------------------------------------
            
            chat_box.controls.append(ft.Text("⚙️ Executando comandos...", italic=True, color="orange"))
            page.update()

            for tool_call in mensagem_ia.tool_calls:
                nome_funcao = tool_call.function.name
                args_raw = tool_call.function.arguments
                
                # Sua correção de segurança do JSON
                if isinstance(args_raw, dict):
                    argumentos = args_raw
                else:
                    argumentos = json.loads(args_raw)
                
                if nome_funcao in FUNCOES_REAIS:
                    funcao_python = FUNCOES_REAIS[nome_funcao]
                    try:
                        resultado = funcao_python(**argumentos)
                    except Exception as ex:
                        resultado = f"Erro: {ex}"
                    
                    historico.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": nome_funcao,
                        "content": str(resultado)
                    })
            
            # Chama a IA de novo para ela comentar o resultado
            resposta_final = pensar(historico, DEFINICOES_PARA_IA)
            texto_resposta = resposta_final.content
            # Salva a resposta final no histórico como dict
            historico.append({"role": "assistant", "content": texto_resposta})

        else:
            texto_resposta = mensagem_ia.content
            historico.append({"role": "assistant", "content": texto_resposta})

        # Exibe a resposta
        chat_box.controls.append(ft.Text(f"🤖 Ragonoid: {texto_resposta}", color="cyan", weight="bold"))
        page.update()
        
        # Fala a resposta (Isso pode travar levemente a tela enquanto fala)
        falar(texto_resposta)

    # 4. Montagem do Layout
    botao_enviar = ft.IconButton(icon=ft.Icons.SEND, on_click=enviar_mensagem, icon_color="blue")
    botao_mic = ft.IconButton(icon=ft.Icons.MIC, on_click=clique_microfone, icon_color="red")
    
    linha_input = ft.Row([campo_texto, botao_mic, botao_enviar])
    
    page.add(
        ft.Container(content=chat_box, expand=True, padding=10),
        ft.Container(content=linha_input, padding=10)
    )

ft.app(target=main)