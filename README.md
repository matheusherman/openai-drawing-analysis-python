# OpenAI Drawing Analysis Python

Este projeto contém um script Python para análise assistida por IA de desenhos técnicos de peças industriais, usando a API da OpenAI com suporte a entrada multimodal (arquivo + texto).

## Funcionalidades

- Upload manual de arquivo (ex: desenho técnico em PDF)
- Execução de múltiplos prompts sequenciais com contexto
- Extração de dimensões, processos de fabricação e estimativas de tempo
- Geração de um JSON final com os dados estruturados
- Compatível com Windows e Linux

## Como usar

### Pré-requisitos

- Python 3.9+
- Biblioteca `openai` (instale com `pip install openai`)
- Chave de API da OpenAI válida

### Execução

1. Configure sua chave da API:

   - Defina a variável de ambiente `OPENAI_API_KEY`  
     **Windows (Prompt de Comando):**
     ```cmd
     set OPENAI_API_KEY=sk-...
     ```
     **Linux/macOS:**
     ```bash
     export OPENAI_API_KEY=sk-...
     ```

   - Ou insira a chave diretamente no código, na variável `openai.api_key`

2. Execute o script:

```bash
python analyze_drawing_windows.py
