# 👨‍💻 Przewodnik dla Deweloperów

Dokumentacja techniczna dla deweloperów chcących rozszerzyć lub zmodyfikować projekt TODO API z AI.

## 🏗️ Architektura Techniczna

### Struktura Projektu

```text
app-todo-api-ai/
├── main.py                 # Główny plik aplikacji
├── requirements.txt        # Zależności Python
├── env.example            # Przykład konfiguracji
├── .env                   # Konfiguracja (ignorowana przez Git)
├── .gitignore             # Pliki ignorowane przez Git
├── LICENSE                 # Licencja MIT
├── README.md              # Dokumentacja główna
├── docs/                  # Dokumentacja techniczna
│   ├── API.md            # Dokumentacja API
│   ├── INSTALACJA.md     # Instrukcja instalacji
│   ├── PRZYKLADY.md      # Przykłady użycia
│   └── DEVELOPER.md      # Ten plik
└── .venv/                 # Środowisko wirtualne (ignorowane)
```

### Komponenty Systemu

```mermaid
graph TB
    A[main.py] --> B[LangChain Agent]
    A --> C[Google Gemini AI]
    A --> D[Todoist API]
    
    B --> E[Tools/Narzędzia]
    E --> F[add_task]
    E --> G[get_tasks]
    E --> H[complete_task]
    
    C --> I[Natural Language Processing]
    D --> J[Todoist.com API]
    
    K[.env] --> A
    L[requirements.txt] --> A
```

## 🔧 Rozwój i Rozszerzanie

### Dodawanie Nowych Narzędzi

#### 1. Podstawowa Struktura Narzędzia

```python
from langchain.tools import tool

@tool
def nazwa_narzedzia(parametr1: str, parametr2: int = None) -> str:
    """
    Opis narzędzia dla AI.
    AI użyje tego opisu aby zdecydować kiedy użyć narzędzia.
    """
    try:
        # Logika narzędzia
        result = wykonaj_akcje(parametr1, parametr2)
        return f"✅ Sukces: {result}"
    except Exception as e:
        return f"❌ Błąd: {str(e)}"
```

#### 2. Przykład: Narzędzie do Pobierania Zadań

```python
@tool
def get_tasks(limit: int = 10, completed: bool = None) -> str:
    """
    Pobiera listę zadań użytkownika.
    Można ograniczyć liczbę zadań i filtrować według statusu.
    """
    try:
        tasks = api.get_tasks()
        
        # Filtrowanie według statusu
        if completed is not None:
            tasks = [t for t in tasks if t.is_completed == completed]
        
        # Ograniczenie liczby
        tasks = tasks[:limit]
        
        if not tasks:
            return "📝 Brak zadań spełniających kryteria."
        
        # Formatowanie wyników
        task_list = []
        for i, task in enumerate(tasks, 1):
            status = "✅" if task.is_completed else "⏳"
            priority = "🔥" * (task.priority or 1)
            task_list.append(f"{i}. {status} {priority} {task.content}")
        
        return f"📋 Znalezione zadania:\n" + "\n".join(task_list)
        
    except Exception as e:
        return f"❌ Błąd podczas pobierania zadań: {str(e)}"
```

#### 3. Przykład: Narzędzie do Wyszukiwania

```python
@tool
def search_tasks(query: str, case_sensitive: bool = False) -> str:
    """
    Wyszukuje zadania zawierające podane słowa kluczowe.
    """
    try:
        tasks = api.get_tasks()
        matching_tasks = []
        
        search_query = query if case_sensitive else query.lower()
        
        for task in tasks:
            task_content = task.content if case_sensitive else task.content.lower()
            
            if search_query in task_content:
                status = "✅" if task.is_completed else "⏳"
                matching_tasks.append(f"{status} {task.content}")
        
        if not matching_tasks:
            return f"🔍 Nie znaleziono zadań zawierających '{query}'."
        
        return f"🔍 Znalezione zadania:\n" + "\n".join(matching_tasks)
        
    except Exception as e:
        return f"❌ Błąd podczas wyszukiwania: {str(e)}"
```

### Modyfikacja Promptu Systemowego

#### Podstawowy Prompt

```python
system_prompt = "Jesteś pomocnym asystentem, który może odpowiadać na pytania i pomagać w wykonywaniu zadań."
```

#### Rozszerzony Prompt

```python
system_prompt = """
Jesteś inteligentnym asystentem do zarządzania zadaniami.

Twoje możliwości:
- Dodawanie nowych zadań do Todoist
- Pobieranie listy zadań
- Wyszukiwanie zadań
- Oznaczanie zadań jako ukończone
- Organizowanie zadań według priorytetów

Zasady:
1. Zawsze odpowiadaj w języku polskim
2. Bądź pomocny i przyjazny
3. Jeśli nie rozumiesz zapytania, poproś o wyjaśnienie
4. Podawaj konkretne informacje o wykonanych akcjach

Format odpowiedzi:
- Używaj emoji do lepszej czytelności
- Grupuj podobne informacje
- Podawaj status wykonania akcji
"""
```

### Konfiguracja Modelu AI

#### Podstawowa Konfiguracja

```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=GEMINI_API_KEY,
    temperature=0.3
)
```

#### Zaawansowana Konfiguracja

```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=GEMINI_API_KEY,
    temperature=0.3,
    max_output_tokens=2048,
    request_timeout=30,
    max_retries=3
)
```

#### Parametry Modelu

| Parametr | Opis | Zakres | Domyślna |
|----------|-----|--------|----------|
| `model` | Model AI | gemini-2.5-flash, gemini-1.5-pro | gemini-2.5-flash |
| `temperature` | Kreatywność | 0.0-1.0 | 0.3 |
| `max_output_tokens` | Maksymalna długość odpowiedzi | 1-8192 | 2048 |
| `request_timeout` | Timeout w sekundach | 1-300 | 30 |
| `max_retries` | Liczba ponownych prób | 1-10 | 3 |

## 🧪 Testowanie

### Testy Jednostkowe

```python
# test_tools.py
import unittest
from unittest.mock import Mock, patch
from main import add_task

class TestTodoTools(unittest.TestCase):
    
    def setUp(self):
        """Przygotowanie testów."""
        self.mock_api = Mock()
    
    @patch('main.api')
    def test_add_task_success(self, mock_api):
        """Test pomyślnego dodania zadania."""
        mock_api.add_task.return_value = Mock(id="123")
        
        result = add_task("Test task", "Test description")
        
        self.assertIn("dodane", result.lower())
        mock_api.add_task.assert_called_once_with(
            content="Test task", 
            description="Test description"
        )
    
    @patch('main.api')
    def test_add_task_error(self, mock_api):
        """Test błędu podczas dodawania zadania."""
        mock_api.add_task.side_effect = Exception("API Error")
        
        result = add_task("Test task")
        
        self.assertIn("błąd", result.lower())
        self.assertIn("api error", result.lower())

if __name__ == '__main__':
    unittest.main()
```

### Testy Integracyjne

```python
# test_integration.py
import os
from dotenv import load_dotenv
from main import agent

class TestIntegration(unittest.TestCase):
    
    def setUp(self):
        """Przygotowanie testów integracyjnych."""
        load_dotenv()
        self.assertTrue(os.getenv("TODO_API_KEY"))
        self.assertTrue(os.getenv("GEMINI_API_KEY"))
    
    def test_agent_basic_response(self):
        """Test podstawowej odpowiedzi agenta."""
        response = agent.invoke({"messages": [("user", "Cześć!")]})
        
        self.assertIn("messages", response)
        self.assertGreater(len(response["messages"]), 0)
    
    def test_agent_add_task(self):
        """Test dodawania zadania przez agenta."""
        response = agent.invoke({
            "messages": [("user", "Dodaj zadanie: 'Test zadanie'")]
        })
        
        self.assertIn("messages", response)
        # Sprawdź czy agent wykonał akcję
        last_message = response["messages"][-1].content
        self.assertIsInstance(last_message, str)

if __name__ == '__main__':
    unittest.main()
```

### Uruchamianie Testów

```bash
# Testy jednostkowe
python -m unittest test_tools.py

# Testy integracyjne
python -m unittest test_integration.py

# Wszystkie testy
python -m unittest discover

# Z pokryciem kodu
pip install coverage
coverage run -m unittest discover
coverage report
coverage html
```

## 🔍 Debugowanie

### Logowanie

```python
import logging

# Konfiguracja logowania
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('debug.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje zadanie z logowaniem debug."""
    logger.debug(f"Rozpoczynam dodawanie zadania: {task}")
    
    try:
        result = api.add_task(content=task, description=description)
        logger.info(f"Zadanie dodane pomyślnie: {result}")
        return f"✅ Zadanie '{task}' zostało dodane."
        
    except Exception as e:
        logger.error(f"Błąd podczas dodawania zadania: {e}")
        return f"❌ Błąd: {str(e)}"
```

### Debugowanie Agenta

```python
# debug_agent.py
def debug_agent_conversation():
    """Debuguje konwersację z agentem."""
    
    # Włącz verbose mode
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
        debug=True  # Włącz debug mode
    )
    
    # Test zapytania
    user_input = "Dodaj zadanie: 'Debug test'"
    print(f"🔍 Input: {user_input}")
    
    response = agent.invoke({"messages": [("user", user_input)]})
    
    print(f"🤖 Output: {response}")
    
    # Analiza odpowiedzi
    for i, message in enumerate(response["messages"]):
        print(f"📝 Message {i}: {type(message).__name__}")
        print(f"   Content: {message.content}")
        if hasattr(message, 'tool_calls'):
            print(f"   Tool calls: {message.tool_calls}")
```

### Profiling Wydajności

```python
# performance_profiler.py
import time
import cProfile
import pstats
from io import StringIO

def profile_agent_performance():
    """Profiluje wydajność agenta."""
    
    def run_agent():
        response = agent.invoke({
            "messages": [("user", "Dodaj zadanie: 'Performance test'")]
        })
        return response
    
    # Profiling z cProfile
    pr = cProfile.Profile()
    pr.enable()
    
    start_time = time.time()
    result = run_agent()
    end_time = time.time()
    
    pr.disable()
    
    # Wyniki
    print(f"⏱️  Czas wykonania: {end_time - start_time:.2f}s")
    
    # Szczegółowe statystyki
    s = StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
    ps.print_stats()
    
    print("📊 Szczegółowe statystyki:")
    print(s.getvalue())
```

## 🚀 Deployment

### Docker

```dockerfile
# Dockerfile
FROM python:3.12-slim

WORKDIR /app

# Kopiuj pliki
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Zmienne środowiskowe
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

# Uruchom aplikację
CMD ["python", "main.py"]
```

```yaml
# docker-compose.yml
version: '3.8'

services:
  todo-ai:
    build: .
    environment:
      - TODO_API_KEY=${TODO_API_KEY}
      - GEMINI_API_KEY=${GEMINI_API_KEY}
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
```

### Środowisko Produkcyjne

```python
# production_config.py
import os
from dotenv import load_dotenv

class ProductionConfig:
    """Konfiguracja dla środowiska produkcyjnego."""
    
    def __init__(self):
        load_dotenv()
        
        # Walidacja kluczy API
        self.validate_api_keys()
        
        # Konfiguracja logowania
        self.setup_logging()
    
    def validate_api_keys(self):
        """Waliduje klucze API."""
        required_keys = ['TODO_API_KEY', 'GEMINI_API_KEY']
        
        for key in required_keys:
            if not os.getenv(key):
                raise ValueError(f"Brak wymaganego klucza API: {key}")
    
    def setup_logging(self):
        """Konfiguruje logowanie dla produkcji."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('app.log'),
                logging.StreamHandler()
            ]
        )
```

## 📊 Monitoring

### Metryki Aplikacji

```python
# metrics.py
from collections import defaultdict
import json
from datetime import datetime

class AppMetrics:
    """Klasa do zbierania metryk aplikacji."""
    
    def __init__(self):
        self.metrics = {
            'requests_total': 0,
            'requests_success': 0,
            'requests_error': 0,
            'tasks_added': 0,
            'api_calls': defaultdict(int),
            'response_times': [],
            'errors': []
        }
    
    def record_request(self, success: bool, response_time: float):
        """Rejestruje żądanie."""
        self.metrics['requests_total'] += 1
        self.metrics['response_times'].append(response_time)
        
        if success:
            self.metrics['requests_success'] += 1
        else:
            self.metrics['requests_error'] += 1
    
    def record_task_added(self):
        """Rejestruje dodane zadanie."""
        self.metrics['tasks_added'] += 1
    
    def record_api_call(self, api_name: str):
        """Rejestruje wywołanie API."""
        self.metrics['api_calls'][api_name] += 1
    
    def record_error(self, error: str):
        """Rejestruje błąd."""
        self.metrics['errors'].append({
            'error': error,
            'timestamp': datetime.now().isoformat()
        })
    
    def get_stats(self):
        """Zwraca statystyki."""
        if self.metrics['requests_total'] > 0:
            success_rate = self.metrics['requests_success'] / self.metrics['requests_total']
        else:
            success_rate = 0
        
        avg_response_time = (
            sum(self.metrics['response_times']) / len(self.metrics['response_times'])
            if self.metrics['response_times'] else 0
        )
        
        return {
            'total_requests': self.metrics['requests_total'],
            'success_rate': success_rate,
            'tasks_added': self.metrics['tasks_added'],
            'avg_response_time': avg_response_time,
            'api_calls': dict(self.metrics['api_calls']),
            'recent_errors': self.metrics['errors'][-10:]  # Ostatnie 10 błędów
        }

# Użycie w aplikacji
metrics = AppMetrics()

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje zadanie z metrykami."""
    start_time = time.time()
    
    try:
        result = api.add_task(content=task, description=description)
        metrics.record_task_added()
        metrics.record_api_call('todoist')
        
        response_time = time.time() - start_time
        metrics.record_request(True, response_time)
        
        return f"✅ Zadanie '{task}' zostało dodane."
        
    except Exception as e:
        metrics.record_error(str(e))
        response_time = time.time() - start_time
        metrics.record_request(False, response_time)
        
        return f"❌ Błąd: {str(e)}"
```

## 🔒 Bezpieczeństwo

### Walidacja Wejścia

```python
import re
from typing import Optional

def validate_task_content(content: str) -> Optional[str]:
    """Waliduje treść zadania."""
    if not content or not content.strip():
        return "Treść zadania nie może być pusta."
    
    if len(content) > 1000:
        return "Treść zadania jest zbyt długa (max 1000 znaków)."
    
    # Sprawdź czy nie zawiera niebezpiecznych znaków
    dangerous_patterns = [
        r'<script.*?>.*?</script>',  # XSS
        r'javascript:',            # JavaScript injection
        r'data:text/html',         # Data URI
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, content, re.IGNORECASE):
            return "Treść zadania zawiera niebezpieczne elementy."
    
    return None  # Walidacja przeszła

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje zadanie z walidacją."""
    # Walidacja treści zadania
    validation_error = validate_task_content(task)
    if validation_error:
        return f"❌ {validation_error}"
    
    # Walidacja opisu
    if description:
        validation_error = validate_task_content(description)
        if validation_error:
            return f"❌ Opis zadania: {validation_error}"
    
    try:
        result = api.add_task(content=task, description=description)
        return f"✅ Zadanie '{task}' zostało dodane."
    except Exception as e:
        return f"❌ Błąd: {str(e)}"
```

### Rate Limiting

```python
from collections import defaultdict
import time

class RateLimiter:
    """Rate limiter dla API calls."""
    
    def __init__(self, max_requests: int = 100, time_window: int = 3600):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = defaultdict(list)
    
    def is_allowed(self, user_id: str = "default") -> bool:
        """Sprawdza czy żądanie jest dozwolone."""
        now = time.time()
        
        # Usuń stare żądania
        self.requests[user_id] = [
            req_time for req_time in self.requests[user_id]
            if now - req_time < self.time_window
        ]
        
        # Sprawdź limit
        if len(self.requests[user_id]) >= self.max_requests:
            return False
        
        # Dodaj nowe żądanie
        self.requests[user_id].append(now)
        return True

# Użycie
rate_limiter = RateLimiter(max_requests=50, time_window=3600)  # 50 żądań na godzinę

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje zadanie z rate limiting."""
    if not rate_limiter.is_allowed():
        return "❌ Przekroczono limit żądań. Spróbuj ponownie później."
    
    try:
        result = api.add_task(content=task, description=description)
        return f"✅ Zadanie '{task}' zostało dodane."
    except Exception as e:
        return f"❌ Błąd: {str(e)}"
```

## 📚 Dokumentacja Kodu

### Docstring Style

```python
@tool
def add_task(task: str, description: str = None) -> str:
    """
    Dodaje nowe zadanie do listy zadań użytkownika.
    
    Args:
        task (str): Treść zadania do dodania.
        description (str, optional): Opis zadania. Defaults to None.
    
    Returns:
        str: Komunikat o statusie operacji.
        
    Raises:
        Exception: W przypadku błędu API Todoist.
        
    Example:
        >>> add_task("Kupić mleko")
        "✅ Zadanie 'Kupić mleko' zostało dodane."
        
        >>> add_task("Projekt", "Ważny projekt do wykonania")
        "✅ Zadanie 'Projekt' zostało dodane."
    """
    # Implementacja...
```

### Type Hints

```python
from typing import List, Optional, Dict, Any
from datetime import datetime

@tool
def get_tasks(
    limit: int = 10,
    completed: Optional[bool] = None,
    project_id: Optional[str] = None
) -> str:
    """
    Pobiera listę zadań z opcjonalnymi filtrami.
    
    Args:
        limit: Maksymalna liczba zadań do zwrócenia.
        completed: Filtr według statusu ukończenia.
        project_id: ID projektu do filtrowania.
    
    Returns:
        Sformatowana lista zadań.
    """
    # Implementacja...
```

---

**Powrót do:** [README.md](../README.md) | [API.md](API.md) | [INSTALACJA.md](INSTALACJA.md) | [PRZYKLADY.md](PRZYKLADY.md)
