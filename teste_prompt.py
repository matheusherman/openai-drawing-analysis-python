import openai
import os

openai.api_key = "sk-123"
def upload_file(filepath):
    print(f"[OpenAI] Fazendo upload do arquivo: {filepath}")
    with open(filepath, "rb") as f:
        file = openai.files.create(file=f, purpose="user_data")
    print(f"[OpenAI] Upload finalizado. File ID: {file.id}")
    return file.id

def send_chat(messages, model="gpt-4.1"):
    response = openai.chat.completions.create(
        model=model,
        messages=messages
    )
    return response.choices[0].message.content

def analyze_drawing(filepath, qtd):
    file_id = upload_file(filepath)
    messages = []

    # 1. System message
    messages.append({
        "role": "system",
        "content": "Você é um especialista em análise de desenhos técnicos de peças industriais."
    })

    # 2. Dimensões da matéria-prima
    messages.append({
        "role": "user",
        "content": [
            {"type": "text", "text": "Quais medidas da matéria-prima preciso comprar pra fabricar essa peça? Com base nas dimensões do desenho"},
            {"type": "file", "file": {"file_id": file_id}}
        ]
    })
    resposta1 = send_chat(messages)
    print("\n🔹 Etapa 1 - Dimensões:")
    print(resposta1)
    messages.append({"role": "assistant", "content": resposta1})

    # 3. Processos de fabricação
    messages.append({
        "role": "user",
        "content": [
            {
                "type": "text",
                "text": """
Quais processos de fabricação são necessários para fabricar a peça em anexo e por quê.

Use exatamente os nomes da lista abaixo para "maquina":
["Torno Convencional", "Torno CNC", "Centro de Usinagem", "Fresadora Convencional", "Retifica Cilindrica", "Retifica Plana", "Eletroerosao", "Penetraçao", "Serra", "Eletroerosao a Fio"]

Responda de forma explicativa.
"""
            },
            {"type": "file", "file": {"file_id": file_id}}
        ]
    })
    resposta2 = send_chat(messages)
    print("\n🔹 Etapa 2 - Processos:")
    print(resposta2)
    messages.append({"role": "assistant", "content": resposta2})

    # 4. Tempo estimado
    messages.append({
        "role": "user",
        "content": [
            {"type": "text", "text": f"Qual o tempo estimado para a produção de {qtd} peças para cada máquina da resposta anterior?"},
            {"type": "file", "file": {"file_id": file_id}}
        ]
    })
    resposta3 = send_chat(messages)
    print("\n🔹 Etapa 3 - Tempo estimado:")
    print(resposta3)
    messages.append({"role": "assistant", "content": resposta3})

    # 5. JSON final
    messages.append({
        "role": "user",
        "content": [
            {
                "type": "text",
                "text": """
Com base nos textos abaixo, gere um JSON com as seguintes informações:
{
  "material": se não encontrado deixar em branco,
  "formato": string, um dos valores: "retangular", "redondo" ou "tubo",
  "dimensoes": objeto com os campos conforme o formato:
      Se "retangular": inclua "espessura", "largura" e "comprimento" (números).
      Se "redondo": inclua "diametro" e "comprimento" (números).
  "processos":
      "maquina": lista com os maquinas,
      "hora": número com o tempo estimado em horas PARA CADA UMA das máquinas escolhidas separadamente
}
Só escreva o JSON, sem explicações ou comentários, e não comece o JSON com ```."""
            },
            {"type": "file", "file": {"file_id": file_id}}
        ]
    })
    resposta_final = send_chat(messages)
    print("\n✅ JSON Final Gerado:")
    print(resposta_final)
    return resposta_final


if __name__ == "__main__":

    caminho_arquivo = input("Digite o caminho do arquivo de desenho (ex: ./peca.pdf): ").strip()
    quantidade = int(input("Digite a quantidade de peças: "))

    resultado = analyze_drawing(caminho_arquivo, quantidade)
