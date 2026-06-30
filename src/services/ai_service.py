import os
from google import genai
from google.genai import types

# O cliente lê automaticamente a variável OPENAI_API_KEY do ambiente
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

async def generar_analise_treino(distancia: float, tempo: float, pace: float, bpm: int) -> str:
    if not client:
        return "Treino registrado! (Análise indisponível: GEMINI_API_KEY não configurada)."

    prompt = f"""
    Você é um treinador de corrida de alta performance e especialista em fisiologia do exercício.
    Analise o seguinte treino de corrida e forneça um feedback técnico, motivador e conciso (máximo 4 frases).
    
    Dados do Treino:
    - Distância: {distancia} km
    - Tempo Total: {tempo} minutos
    - Pace Médio: {pace} min/km
    - Batimentos Cardíacos Médios (BPM): {bpm} bpm
    
    No feedback, avalie se o esforço foi condizente com o pace e dê uma dica prática para os próximos treinos.
    """
    
    try:
        # Executa a chamada usando o modelo recomendado para texto e velocidade (gemini-2.5-flash)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=200,
                temperature=0.7,
            )
        )
        return response.text.strip()
    except Exception as e:
        return f"Treino registrado com sucesso! (Erro ao gerar análise: {str(e)})"