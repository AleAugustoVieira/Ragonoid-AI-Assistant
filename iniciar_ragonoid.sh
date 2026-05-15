#!/bin/bash

# 1. Entra na pasta onde este arquivo está (garante que acha o .env)
cd "$(dirname "$0")"

# 2. Ativa o ambiente virtual (ajuste o nome se não for .venv)
source .venv/bin/activate

# 3. Roda a IA
python3 main.py

# 4. Impede que a tela feche sozinha quando acabar/der erro
echo "------------------------------------------------"
read -p "Pressione [Enter] para fechar..."#!/bin/bash

# 1. Entra na pasta do projeto (Importante por causa dos caminhos relativos)
cd "/home/alexandre-vieira/Meus Arquivos/Projetos/ProjetoRagonoid"

# 2. Roda o Python do ambiente virtual
./.venv/bin/python app.py