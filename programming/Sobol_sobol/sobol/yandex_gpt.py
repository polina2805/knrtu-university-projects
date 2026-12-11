# 🤖 sobol/yandex_gpt.py
# Утилиты для работы с YandexGPT API

import requests
from django.conf import settings


def generate_text(prompt: str, system_prompt: str = None, max_tokens: int = 200) -> str:
    """Генерирует текст с помощью YandexGPT"""
    
    messages = []
    if system_prompt:
        messages.append({'role': 'system', 'text': system_prompt})
    messages.append({'role': 'user', 'text': prompt})
    
    # 🆕 Выбираем модель: lite (бесплатно) или pro (платно)
    model_version = 'yandexgpt-lite'  # 👈 Бесплатная версия
    
    payload = {
        'modelUri': f'gpt://{settings.YANDEX_FOLDER_ID}/{model_version}/latest',
        'completionOptions': {
            'stream': False,
            'temperature': 0.3,
            'maxTokens': max_tokens
        },
        'messages': messages
    }
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Api-Key {settings.YANDEX_GPT_API_KEY}'
    }
    
    try:
        response = requests.post(
            settings.YANDEX_GPT_URL,
            json=payload,
            headers=headers,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        return result['result']['alternatives'][0]['message']['text']
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Ошибка запроса: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"📄 Ответ сервера: {e.response.text}")
        return "⚠️ Не удалось получить ответ от ИИ."
    except (KeyError, IndexError) as e:
        print(f"❌ Ошибка парсинга: {e}")
        return "⚠️ Неверный формат ответа."