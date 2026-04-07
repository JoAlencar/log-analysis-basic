# 📊 Análise Básica de Logs

## 🎯 Objetivo
Realizar uma análise simples de logs para identificar padrões de acesso e possíveis erros.

## 🧠 Funcionalidades
- Contagem de acessos por IP
- Identificação de registros com erro (status diferente de 200)
- Identificação do IP com maior número de acessos

## 🛠 Tecnologias
- Python
- Pandas

## 📁 Estrutura do Projeto
- analysis.py → Script principal de análise
- logs.csv → Base de dados simulada

## 🚀 Como executar

1. Instale a dependência:
pip install pandas

2. Execute o script:
python analysis.py


## 📌 Exemplo de saída

- Lista de IPs com quantidade de acessos
- Registros com erros (403, 500, etc.)
- IP com maior volume de requisições

## 🔒 Observação
Os dados utilizados são fictícios (IPs privados), utilizados apenas para fins de estudo.

## 📈 Possíveis melhorias
- Visualização gráfica dos dados
- Detecção de comportamento suspeito
- Integração com logs reais