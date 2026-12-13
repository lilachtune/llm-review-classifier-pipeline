# LLM API Pipeline: Customer Review Classification

A Python script that reads customer reviews from a CSV file, sends them to a Large Language Model via an HTTP API, parses structured JSON responses, and exports sentiment and topic classifications to a new CSV file.

Uses the [BlockRun](https://blockrun.ai) API (`nvidia/llama-4-maverick` model).

## How It Works

1. Load input reviews from `input.csv`.
2. Build a structured classification prompt for the LLM.
3. Send the request via the chat completions API.
4. Parse the returned JSON object (`sentiment` and `topic`).
5. Write the classified results to `output.csv`.

## Task Definition

Each review is classified into two fields:

- **Sentiment**: `positive`, `negative`, or `neutral`.
- **Topic**: a concise 1–3 word summary of the review's subject (e.g., product, delivery, purchase quality).

Example:

> *Input*: «Доставка задержалась и посылка пришла повреждённой.»  
> *Output*: `sentiment`: `negative`, `topic`: `доставка`

## Project Structure

- `input.csv` — input table containing a `review` column.
- `pipeline.py` — main script that reads `input.csv`, calls the LLM API, and writes `output.csv`.
- `output.csv` — generated output table with `review`, `sentiment`, and `topic` columns.
- `demonstration_of_working.mp4` — video demonstration of the pipeline in action.
- `README.md` — project documentation.

## Usage

### Install Dependencies

```bash
pip install requests
```

### Run the Pipeline

Ensure `input.csv` is present in the project root with a `review` header column, then run:

```bash
python pipeline.py
```

Once finished, the results will be saved to `output.csv`.

## Example `input.csv`

```csv
review
Очень нравится этот товар! Работает именно так как описано.
Доставка задержалась и посылка пришла повреждённой.
Нормальный сервис ничего особенного но и плохим не назовёшь.
Худший опыт в моей жизни больше никогда здесь не куплю.
Очень доволен покупкой качество отличное.
Не понравилось товар совсем не соответствует описанию.
Средний товар цена приемлемая но ожидал лучшего качества.
```

## Example `output.csv`

```csv
review,sentiment,topic
Очень нравится этот товар! Работает именно так как описано.,positive,товар
Доставка задержалась и посылка пришла повреждённой.,negative,доставка
Нормальный сервис ничего особенного но и плохим не назовёшь.,neutral,сервис
Худший опыт в моей жизни больше никогда здесь не куплю.,negative,покупка
Очень доволен покупкой качество отличное.,positive,качество покупки
Не понравилось товар совсем не соответствует описанию.,negative,товар не соответствует
Средний товар цена приемлемая но ожидал лучшего качества.,neutral,качество товара
```
