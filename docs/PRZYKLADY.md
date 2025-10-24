# 💡 Przykłady Użycia

Praktyczne przykłady i scenariusze użycia TODO API z AI.

## 🚀 Podstawowe Przykłady

### 1. Proste Dodawanie Zadań

```python
# main.py
user_prompt = "Dodaj zadanie: 'kupić mleko'"
```

**Oczekiwany wynik:**

```text
=== ODPOWIEDŹ AGENTA ===
Zadanie kupić mleko dodane
```

### 2. Zadania z Opisem

```python
user_prompt = "Dodaj zadanie: 'Przygotować prezentację' z opisem 'Prezentacja dla zespołu o nowych funkcjach'"
```

**Oczekiwany wynik:**

```text
=== ODPOWIEDŹ AGENTA ===
Zadanie Przygotować prezentację dodane
```

### 3. Naturalne Zapytania

```python
# AI rozumie różne formy zapytań
user_prompt = "Muszę kupić chleb i mleko"
user_prompt = "Dodaj do listy: wyczyścić samochód"
user_prompt = "Zapisz mi zadanie: naprawić kran"
```

## 🎯 Scenariusze Użycia

### Scenariusz 1: Planowanie Dnia

```python
# Lista zadań na cały dzień
tasks = [
    "Dodaj zadanie: 'Zrobić zakupy'",
    "Dodaj zadanie: 'Przygotować obiad'", 
    "Dodaj zadanie: 'Odebrać dzieci ze szkoły'",
    "Dodaj zadanie: 'Przygotować się do spotkania'"
]

for task in tasks:
    user_prompt = task
    response = agent.invoke({"messages": [("user", user_prompt)]})
    print(f"✅ {response['messages'][-1].content}")
```

### Scenariusz 2: Planowanie Projektu

```python
# Zadania projektowe z opisami
project_tasks = [
    "Dodaj zadanie: 'Analiza wymagań' z opisem 'Przeanalizować wymagania klienta i przygotować dokumentację'",
    "Dodaj zadanie: 'Projektowanie architektury' z opisem 'Zaprojektować strukturę bazy danych i API'",
    "Dodaj zadanie: 'Implementacja' z opisem 'Napisać kod zgodnie z projektem'",
    "Dodaj zadanie: 'Testowanie' z opisem 'Przeprowadzić testy jednostkowe i integracyjne'",
    "Dodaj zadanie: 'Deployment' z opisem 'Wdrożyć aplikację na serwer produkcyjny'"
]

for task in project_tasks:
    user_prompt = task
    response = agent.invoke({"messages": [("user", user_prompt)]})
    print(f"📋 {response['messages'][-1].content}")
```

### Scenariusz 3: Planowanie Zakupów

```python
# Lista zakupów jako zadania
shopping_list = [
    "Dodaj zadanie: 'Kupić mleko'",
    "Dodaj zadanie: 'Kupić chleb'",
    "Dodaj zadanie: 'Kupić jajka'",
    "Dodaj zadanie: 'Kupić owoce'",
    "Dodaj zadanie: 'Kupić warzywa'"
]

print("🛒 Dodawanie listy zakupów...")
for item in shopping_list:
    user_prompt = item
    response = agent.invoke({"messages": [("user", user_prompt)]})
    print(f"  {response['messages'][-1].content}")
```

## 🔧 Rozszerzone Przykłady

### Przykład 1: Interaktywna Aplikacja

```python
# interactive_todo.py
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from todoist_api_python.api import TodoistAPI

load_dotenv()

# Konfiguracja
api = TodoistAPI(os.getenv("TODO_API_KEY"))
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    api_key=os.getenv("GEMINI_API_KEY"), 
    temperature=0.3
)

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje nowe zadanie do listy zadań użytkownika."""
    try:
        result = api.add_task(content=task, description=description)
        return f"✅ Zadanie '{task}' zostało dodane pomyślnie."
    except Exception as e:
        return f"❌ Błąd: {str(e)}"

@tool
def get_tasks() -> str:
    """Pobiera listę wszystkich zadań użytkownika."""
    try:
        tasks = api.get_tasks()
        if not tasks:
            return "📝 Nie masz żadnych zadań."
        
        task_list = []
        for i, task in enumerate(tasks[:10], 1):
            status = "✅" if task.is_completed else "⏳"
            task_list.append(f"{i}. {status} {task.content}")
        
        return f"📋 Twoje zadania:\n" + "\n".join(task_list)
    except Exception as e:
        return f"❌ Błąd: {str(e)}"

# Tworzenie agenta
tools = [add_task, get_tasks]
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="Jesteś pomocnym asystentem do zarządzania zadaniami. Możesz dodawać zadania i pokazywać listę zadań."
)

# Interaktywna pętla
print("🤖 TODO AI Assistant - Wpisz 'exit' aby zakończyć")
print("=" * 50)

while True:
    user_input = input("\n💬 Twoja wiadomość: ").strip()
    
    if user_input.lower() in ['exit', 'quit', 'wyjście']:
        print("👋 Do widzenia!")
        break
    
    if not user_input:
        continue
    
    try:
        response = agent.invoke({"messages": [("user", user_input)]})
        print(f"🤖 {response['messages'][-1].content}")
    except Exception as e:
        print(f"❌ Błąd: {str(e)}")
```

### Przykład 2: Batch Processing

```python
# batch_tasks.py
def add_multiple_tasks(tasks_list):
    """Dodaje wiele zadań na raz."""
    results = []
    
    for task_data in tasks_list:
        if isinstance(task_data, str):
            # Proste zadanie
            user_prompt = f"Dodaj zadanie: '{task_data}'"
        else:
            # Zadanie z opisem
            user_prompt = f"Dodaj zadanie: '{task_data['task']}' z opisem '{task_data['description']}'"
        
        try:
            response = agent.invoke({"messages": [("user", user_prompt)]})
            results.append({
                'task': task_data,
                'status': 'success',
                'response': response['messages'][-1].content
            })
        except Exception as e:
            results.append({
                'task': task_data,
                'status': 'error',
                'response': str(e)
            })
    
    return results

# Użycie
tasks_to_add = [
    "Kupić mleko",
    "Przygotować prezentację",
    {"task": "Naprawić kran", "description": "Wymienić uszczelkę w kranie w kuchni"},
    "Odebrać dzieci ze szkoły",
    "Przygotować obiad"
]

print("📝 Dodawanie wielu zadań...")
results = add_multiple_tasks(tasks_to_add)

for result in results:
    status_icon = "✅" if result['status'] == 'success' else "❌"
    print(f"{status_icon} {result['task']}: {result['response']}")
```

### Przykład 3: Zaawansowane Narzędzia

```python
# advanced_tools.py
@tool
def add_task_with_priority(task: str, priority: int = 1, description: str = None) -> str:
    """Dodaje zadanie z określonym priorytetem (1-4)."""
    try:
        result = api.add_task(
            content=task, 
            description=description,
            priority=priority
        )
        priority_text = ["Bardzo niski", "Niski", "Średni", "Wysoki"][priority-1]
        return f"✅ Zadanie '{task}' dodane z priorytetem {priority_text}."
    except Exception as e:
        return f"❌ Błąd: {str(e)}"

@tool
def add_task_with_due_date(task: str, due_date: str, description: str = None) -> str:
    """Dodaje zadanie z określonym terminem wykonania."""
    try:
        from datetime import datetime
        due_datetime = datetime.strptime(due_date, "%Y-%m-%d")
        
        result = api.add_task(
            content=task,
            description=description,
            due_date=due_datetime
        )
        return f"✅ Zadanie '{task}' dodane z terminem {due_date}."
    except Exception as e:
        return f"❌ Błąd: {str(e)}"

@tool
def search_tasks(query: str) -> str:
    """Wyszukuje zadania zawierające podane słowa kluczowe."""
    try:
        tasks = api.get_tasks()
        matching_tasks = []
        
        for task in tasks:
            if query.lower() in task.content.lower():
                status = "✅" if task.is_completed else "⏳"
                matching_tasks.append(f"{status} {task.content}")
        
        if not matching_tasks:
            return f"🔍 Nie znaleziono zadań zawierających '{query}'."
        
        return f"🔍 Znalezione zadania:\n" + "\n".join(matching_tasks)
    except Exception as e:
        return f"❌ Błąd: {str(e)}"

# Rozszerzony agent
advanced_tools = [
    add_task, 
    add_task_with_priority, 
    add_task_with_due_date, 
    search_tasks
]

advanced_agent = create_agent(
    model=llm,
    tools=advanced_tools,
    system_prompt="""
    Jesteś zaawansowanym asystentem do zarządzania zadaniami.
    
    Możesz:
    - Dodawać zwykłe zadania
    - Dodawać zadania z priorytetem (1-4)
    - Dodawać zadania z terminem wykonania
    - Wyszukiwać istniejące zadania
    
    Zawsze odpowiadaj w języku polskim.
    """
)
```

## 🎨 Przykłady Interfejsu

### Przykład 1: CLI Interface

```python
# cli_interface.py
import argparse

def main():
    parser = argparse.ArgumentParser(description='TODO AI Assistant')
    parser.add_argument('task', help='Zadanie do dodania')
    parser.add_argument('--description', '-d', help='Opis zadania')
    parser.add_argument('--priority', '-p', type=int, choices=[1,2,3,4], 
                        help='Priorytet zadania (1-4)')
    
    args = parser.parse_args()
    
    # Budowanie promptu
    if args.priority:
        user_prompt = f"Dodaj zadanie: '{args.task}' z priorytetem {args.priority}"
    else:
        user_prompt = f"Dodaj zadanie: '{args.task}'"
    
    if args.description:
        user_prompt += f" z opisem '{args.description}'"
    
    # Wykonanie
    response = agent.invoke({"messages": [("user", user_prompt)]})
    print(response['messages'][-1].content)

if __name__ == "__main__":
    main()
```

**Użycie:**

```bash
python cli_interface.py "Kupić mleko"
python cli_interface.py "Przygotować prezentację" --description "Prezentacja dla zespołu" --priority 3
```

### Przykład 2: Web Interface (Flask)

```python
# web_interface.py
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# HTML Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>TODO AI Assistant</title>
    <meta charset="utf-8">
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .form-group { margin: 10px 0; }
        input, textarea, button { width: 100%; padding: 10px; margin: 5px 0; }
        button { background: #007bff; color: white; border: none; cursor: pointer; }
        .response { background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 5px; }
    </style>
</head>
<body>
    <h1>🤖 TODO AI Assistant</h1>
    
    <form method="POST">
        <div class="form-group">
            <label>Zadanie:</label>
            <input type="text" name="task" placeholder="Wpisz zadanie..." required>
        </div>
        
        <div class="form-group">
            <label>Opis (opcjonalne):</label>
            <textarea name="description" placeholder="Opis zadania..."></textarea>
        </div>
        
        <button type="submit">Dodaj Zadanie</button>
    </form>
    
    {% if response %}
    <div class="response">
        <strong>Odpowiedź AI:</strong><br>
        {{ response }}
    </div>
    {% endif %}
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/', methods=['POST'])
def add_task():
    task = request.form.get('task')
    description = request.form.get('description')
    
    if not task:
        return render_template_string(HTML_TEMPLATE, response="❌ Proszę podać zadanie!")
    
    # Budowanie promptu
    user_prompt = f"Dodaj zadanie: '{task}'"
    if description:
        user_prompt += f" z opisem '{description}'"
    
    try:
        response = agent.invoke({"messages": [("user", user_prompt)]})
        ai_response = response['messages'][-1].content
        return render_template_string(HTML_TEMPLATE, response=ai_response)
    except Exception as e:
        return render_template_string(HTML_TEMPLATE, response=f"❌ Błąd: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
```

## 📊 Monitoring i Analiza

### Przykład: Logowanie Aktywności

```python
# monitoring.py
import logging
import json
from datetime import datetime

# Konfiguracja logowania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('todo_ai.log'),
        logging.StreamHandler()
    ]
)

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje nowe zadanie z logowaniem."""
    start_time = datetime.now()
    
    try:
        result = api.add_task(content=task, description=description)
        
        # Logowanie sukcesu
        logging.info(f"✅ Zadanie dodane: {task}")
        
        # Szczegółowe logowanie
        log_data = {
            'action': 'add_task',
            'task': task,
            'description': description,
            'timestamp': start_time.isoformat(),
            'status': 'success',
            'execution_time': (datetime.now() - start_time).total_seconds()
        }
        
        logging.info(f"📊 Log data: {json.dumps(log_data)}")
        
        return f"✅ Zadanie '{task}' zostało dodane pomyślnie."
        
    except Exception as e:
        # Logowanie błędu
        logging.error(f"❌ Błąd podczas dodawania zadania '{task}': {str(e)}")
        
        error_data = {
            'action': 'add_task',
            'task': task,
            'error': str(e),
            'timestamp': start_time.isoformat(),
            'status': 'error'
        }
        
        logging.error(f"📊 Error data: {json.dumps(error_data)}")
        
        return f"❌ Błąd: {str(e)}"
```

### Przykład: Statystyki Użycia

```python
# statistics.py
import json
from collections import defaultdict
from datetime import datetime, timedelta

class TodoAIStats:
    def __init__(self):
        self.stats_file = 'todo_stats.json'
        self.stats = self.load_stats()
    
    def load_stats(self):
        try:
            with open(self.stats_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {
                'total_tasks': 0,
                'daily_tasks': defaultdict(int),
                'task_categories': defaultdict(int),
                'errors': 0
            }
    
    def save_stats(self):
        with open(self.stats_file, 'w') as f:
            json.dump(self.stats, f, indent=2)
    
    def record_task_added(self, task: str):
        today = datetime.now().strftime('%Y-%m-%d')
        self.stats['total_tasks'] += 1
        self.stats['daily_tasks'][today] += 1
        
        # Kategoryzacja zadań
        if 'kupić' in task.lower() or 'zakupy' in task.lower():
            self.stats['task_categories']['zakupy'] += 1
        elif 'praca' in task.lower() or 'projekt' in task.lower():
            self.stats['task_categories']['praca'] += 1
        elif 'dom' in task.lower() or 'sprzątanie' in task.lower():
            self.stats['task_categories']['dom'] += 1
        else:
            self.stats['task_categories']['inne'] += 1
        
        self.save_stats()
    
    def record_error(self):
        self.stats['errors'] += 1
        self.save_stats()
    
    def get_stats(self):
        return {
            'total_tasks': self.stats['total_tasks'],
            'today_tasks': self.stats['daily_tasks'][datetime.now().strftime('%Y-%m-%d')],
            'categories': dict(self.stats['task_categories']),
            'error_rate': self.stats['errors'] / max(self.stats['total_tasks'], 1)
        }

# Użycie w narzędziu
stats = TodoAIStats()

@tool
def add_task(task: str, description: str = None) -> str:
    """Dodaje zadanie z trackingiem statystyk."""
    try:
        result = api.add_task(content=task, description=description)
        stats.record_task_added(task)
        return f"✅ Zadanie '{task}' zostało dodane."
    except Exception as e:
        stats.record_error()
        return f"❌ Błąd: {str(e)}"

@tool
def get_statistics() -> str:
    """Pokazuje statystyki użycia aplikacji."""
    stats_data = stats.get_stats()
    return f"""
    📊 Statystyki TODO AI:
    • Łącznie zadań: {stats_data['total_tasks']}
    • Dzisiaj: {stats_data['today_tasks']}
    • Kategorie: {stats_data['categories']}
    • Wskaźnik błędów: {stats_data['error_rate']:.1%}
    """
```

## 🚀 Gotowe do Użycia

Wszystkie przykłady są gotowe do uruchomienia po skonfigurowaniu środowiska zgodnie z instrukcjami w [INSTALACJA.md](INSTALACJA.md).

**Następne kroki:**

1. Skopiuj wybrany przykład do nowego pliku
2. Uruchom: `python nazwa_pliku.py`
3. Eksperymentuj z różnymi zapytaniami
4. Rozszerzaj funkcjonalność według potrzeb

---

**Powrót do:** [README.md](../README.md) | [API.md](API.md) | [INSTALACJA.md](INSTALACJA.md)
