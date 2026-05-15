import ollama

# Mantemos a classe para o app.py não quebrar
class RespostaIA:
    def __init__(self, content, tool_calls=None):
        self.content = content
        self.tool_calls = tool_calls

def pensar(historico, ferramentas=None):
    print("DEBUG: Pensando...")
    
    try:
        # Prepara os parâmetros para o Ollama
        opcoes = {
            'model': 'llama3.1',
            'messages': historico,  # Agora passamos a lista DIRETO (sem converter pra string)
        }
        
        # Só adiciona ferramentas se elas existirem
        if ferramentas:
            opcoes['tools'] = ferramentas

        # Chama a IA
        response = ollama.chat(**opcoes)
        
        # Processa a resposta
        msg_dict = response['message']
        texto = msg_dict.get('content', '')
        tools = msg_dict.get('tool_calls', None)
        
        # Se vier ferramenta, o texto as vezes vem None, garantimos string vazia
        if texto is None:
            texto = ""
            
        return RespostaIA(texto, tools)

    except Exception as e:
        print(f"ERRO CRÍTICO NO CÉREBRO: {e}")
        return RespostaIA(f"Erro interno: {e}")