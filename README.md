# Analisador de Logs de Integração (Python)

> Projeto de portfólio/demonstração. Dados de exemplo são fictícios.

## Problema
Em integrações entre sistemas, achar onde está o erro em milhares de linhas de log é lento e manual. Esta CLI lê o log, agrupa os erros e entrega um relatório direto: qual endpoint quebra, de qual IP vem o problema e o que está lento.

## Funcionalidades
- Parse de linhas de log de API (IP, método, caminho, status, tempo de resposta)
- Taxa de erro, erros por endpoint e por IP de origem
- Top 5 requisições mais lentas
- Saída em Markdown (para colar em chamado/PR) ou JSON (para automatizar)

## Como rodar
```bash
python3 analyzer.py exemplo.log          # relatório em Markdown
python3 analyzer.py exemplo.log --json   # relatório em JSON
python3 -m unittest -v                   # testes
```
Sem dependências externas — só a biblioteca padrão do Python 3.

## Tecnologias
Python 3 · regex · dataclasses · collections.Counter · unittest

## Estrutura
- `analyzer.py` — parser, agregações e CLI
- `test_analyzer.py` — testes automatizados
- `exemplo.log` — log fictício para testar

## O que demonstra
Automação de diagnóstico de integração: transformar log bruto em decisão (onde corrigir primeiro), com código testado e sem dependências.
