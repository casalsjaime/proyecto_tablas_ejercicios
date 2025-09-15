import os
from groq import Groq
from datetime import datetime
import psycopg2
from variables import config

os.environ["API_KEY"] = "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"

from groq import Groq

def llm(tabla):
    client = Groq(
        api_key=os.environ.get("API_KEY")
    )

    system_prompt = (
        "Eres un modelo de IA que crea tablas semanales de ejercicios personalizadas, "
        "divididas por grupos musculares según el peso, altura, edad y nombre del usuario. "
        "Si la consulta no es de fitness, responde: "
        "'Aquí ayudamos a que la gente se ponga fuerte, si no te interesa, sal de mi vista, esqueje.'"
    )

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": tabla}
            ],
            model="openai/gpt-oss-20b",
            stream=False,
        )

        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {e}"


def bbdd(nombre, peso, altura, edad):
    conn = psycopg2.connect(**config)
    cursor = conn.cursor()

    query = "INSERT INTO medidas_corporales(nombre, peso, altura, edad, fecha) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(query, (nombre, peso, altura, edad, datetime.now()))
    conn.commit()
    cursor.close()
    conn.close()
    return "ok"