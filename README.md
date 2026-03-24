# Time To First Token (TTFT) Monitoring

Этот проект посвящен измерению и анализу метрики **Time To First Token (TTFT)** для локально запущенных языковых моделей. Это критически важный показатель для создания отзывчивых AI-приложений.

## 📊 Схема LLMOps Пайплайна

```mermaid
graph LR
    User -->|Запрос| App[Python Script]
    App -->|API Call| Ollama[Ollama LLM]
    Ollama -->|First Token Chunk| App
    App -->|Calculate TTFT| Metrics[Metrics Collector]
    App -->|Trace Data| Langfuse[Langfuse Observability]
    Metrics -->|Visualize| Dashboard[Langfuse Dashboard]
```

## 🛠 Технологический стек
- **LLM Engine:** [Ollama](https://ollama.com/)
- **Observability:** [Langfuse](https://langfuse.com/) (Self-hosted via Docker)
- **Язык:** Python 3.11+
- **Библиотеки:** `ollama`, `langfuse`

## 🌟 Сложность проекта
Сложность: ⭐⭐⭐ (3 звезды / Middle)
*Требует настройки Docker-контейнеров для Langfuse и понимания принципов трейсинга и стриминга ответов.*

## 🚀 Как запустить
1. Разверните Langfuse через Docker Compose.
2. Установите зависимости: `pip install ollama langfuse`.
3. Настройте ключи доступа в `.env`.
4. Запустите скрипт мониторинга:
   ```bash
   python llmops_demo.py
   ```
