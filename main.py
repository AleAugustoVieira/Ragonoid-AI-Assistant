import json
from cerebro import pensar
from ferramentas import FUNCOES_REAIS, DEFINICOES_PARA_IA
from voz import falar

print(" Ragonoid Iniciado. (Digite 'sair' para encerrar)")

# Memória de curto prazo (RAM da IA)
historico = [
    {"role": "system", "content": "Você é uma IA assistente inteligente e modular."}
]

while True:
    usuario_input = input("\n Você: ")
    if usuario_input.lower() in ["sair", "exit"]:
        break

    # 1. Adiciona a pergunta do usuário na memória
    historico.append({"role": "user", "content": usuario_input})

    # 2. O Cérebro pensa
    print(" Pensando...")
    mensagem_ia = pensar(historico, DEFINICOES_PARA_IA)

    # 3. Verifica se o cérebro quer usar uma ferramenta
    if mensagem_ia.tool_calls:
        # Adiciona a intenção da IA na memória
        historico.append(mensagem_ia)

        for tool_call in mensagem_ia.tool_calls:
            nome_funcao = tool_call.function.name
            argumentos = json.loads(tool_call.function.arguments)
            
            print(f" Executando ferramenta: {nome_funcao}...")

            # --- A MÁGICA DA ARQUITETURA MODULAR ---
            # Busca a função no dicionário e executa sem precisar de IFs
            if nome_funcao in FUNCOES_REAIS:
                funcao_python = FUNCOES_REAIS[nome_funcao]
                try:
                    resultado = funcao_python(**argumentos)
                except Exception as e:
                    resultado = f"ERRO: {str(e)}"
                
                # Guarda o resultado
                historico.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": nome_funcao,
                    "content": str(resultado)
                })
            else:
                print(f" Erro: Função {nome_funcao} não encontrada no mapeamento.")
        
        # 4. Chama o cérebro de novo para ele ler o resultado e responder você
        resposta_final = pensar(historico,DEFINICOES_PARA_IA)
        texto_final = resposta_final.content
        
        print (f"IA: {texto_final}")
        
        falar(texto_final)
        
        historico.append({"role": "assistant", "content": texto_final})

    else:
        # Se não usou ferramenta, só responde
        texto_final = mensagem_ia.content
        print(f"IA: {texto_final}")
        
        falar(texto_final)
        
        historico.append({"role": "assistant", "content": texto_final})