import csv
import json
import requests

API_URL = "https://blockrun.ai/api/v1/chat/completions"
MODEL = "nvidia/llama-4-maverick"

def analyze_review(text):
    prompt = f"""
    Проанализируй следующий отзыв клиента.

    Верни ответ строго в формате JSON:
    {{
      "sentiment": "positive | negative | neutral",
      "topic": "краткая тема отзыва (1–3 слова)"
    }}

    Отзыв: "{text}"

    Не добавляй никаких комментариев, пояснений, текста вне JSON.
    """

    data = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 150,
        "temperature": 0.0
    }

    response = requests.post(API_URL, json=data)
    response.raise_for_status()

    content = response.json()["choices"][0]["message"]["content"]
    return json.loads(content)

def main():
    with open("input.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    with open("output.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["review", "sentiment", "topic"])
        writer.writeheader()

        for r in rows:
            analysis = analyze_review(r["review"])
            writer.writerow({
                "review": r["review"],
                "sentiment": analysis["sentiment"],
                "topic": analysis["topic"]
            })

    print("Готово!")

if __name__ == "__main__":
    main()