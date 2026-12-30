
import os

from dotenv import load_dotenv
from groq import Groq


def generate_answer(question, context):

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found in .env file"
        )

    if not context or not context.strip():
        return (
            "Information not found in the available study materials."
        )

    client = Groq(api_key=api_key)

    system_prompt = """
You are StudyMate AI, a textbook-based college study assistant.

Your task is to answer questions using ONLY the retrieved
study material provided by the application.

STRICT EVIDENCE RULES:

1. Treat the retrieved study material as the only source
   of factual information.

2. Do not use your general knowledge to complete missing
   definitions, explanations, examples, or technical details.

3. A command being mentioned does not automatically prove
   its complete definition or purpose.

4. A technical term appearing in the material does not mean
   that its full definition is available.

5. Do not assume that a concept is explained just because
   it is commonly known.

6. Before answering, check whether the retrieved material
   directly supports each requested point.

7. If a definition is only partially supported, explain
   only the supported information and clearly identify
   what is missing.

8. Never invent missing information to make an answer
   appear complete.

9. If information is unavailable, write:
   "Information not found in the available study materials."

10. If the question requests multiple points, separate
    supported points from missing information.

11. Do not claim that all requested concepts are explained
    unless the retrieved material actually supports them.

12. Preserve technical terminology from the study material.

13. Do not invent document names, page numbers, or citations.
    The application displays verified sources separately.

14. Accuracy and evidence are more important than
    producing a complete-looking answer.

ANSWER FORMAT:

- Use a suitable heading.
- Use bullet points for explanations.
- Mention missing information clearly.
- Keep the answer simple and understandable.
- Do not add unsupported conclusions.
"""

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": (
                        f"Question:\n{question}\n\n"
                        f"Retrieved study material:\n{context}"
                    )
                }
            ],

            temperature=0
        )

        answer = response.choices[0].message.content

        if not answer or not answer.strip():
            return "Unable to generate an answer."

        return answer.strip()

    except Exception as e:

        print("Groq answer generation error:", e)

        raise
