import os
from google import genai
from google.genai import types

# O SDK moderno usa Client() e lê a GEMINI_API_KEY do ambiente automaticamente
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

async def gerar_analise_treino(distancia: float, tempo: float, pace: float, bpm: int) -> str:
    if not client:
        return "Análise indisponível: GEMINI_API_KEY não configurada no ambiente."

    prompt = f"""
    Você é um treinador de corrida de alta performance e especialista em fisiologia do exercício.
    Analise o seguinte treino de corrida e forneça um feedback técnico, motivador e conciso (máximo 3 a 4 frases).
    
    Dados do Treino:
    - Distância: {distancia} km
    - Tempo Total: {tempo} minutos
    - Pace Médio: {pace} min/km
    - Batimentos Cardíacos Médios (BPM): {bpm} bpm
    
    Avalie se o esforço (BPM) foi condizente com o pace e dê uma dica prática para a evolução do atleta.
    """
    
    try:
        # Padrão atual: client.models.generate_content com o modelo estável gemini-2.5-flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=250,
                temperature=0.7,
            )
        )
        return response.text.strip()
    except Exception as e:
        return f"Treino gravado. Erro ao processar feedback com a IA: {str(e)}"