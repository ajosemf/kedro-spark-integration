#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="dataflow_env"
PYTHON_VERSION="3.10"

echo ">>> Criando ambiente Conda: $ENV_NAME com Python $PYTHON_VERSION..."
conda create -n $ENV_NAME python=$PYTHON_VERSION -y

echo ">>> Instalando pacotes do requirements.txt..."
conda run -n $ENV_NAME pip install -r requirements.txt

echo ">>> Instalando conda-pack..."
conda install -n $ENV_NAME -c conda-forge conda-pack -y

echo ">>> Empacotando o ambiente com conda-pack..."
conda run -n $ENV_NAME conda-pack -o conda_env/env.tar.gz
echo ">>> Ambiente empacotado em conda_env/env.tar.gz"

echo ">>> Removendo o ambiente Conda criado..."
conda remove -n $ENV_NAME --all -y

echo ">>> Ambiente Conda $ENV_NAME removido."
echo ">>> Processo concluído."
