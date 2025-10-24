# 📚 Dokumentacja API

Kompletna dokumentacja funkcji i interfejsów dostępnych w projekcie TODO API z AI.

## 🏗️ Architektura Systemu

### Komponenty Główne

```mermaid
graph TD
    A[Użytkownik] --> B[main.py]
    B --> C[LangChain Agent]
    C --> D[Google Gemini AI]
    C --> E[Tools/Narzędzia]
    E --> F[Todoist API]
    F --> G[Todoist.com]
    
    B --> H[Zmienne Środowiskowe]
    H --> I[.env file]
```

### Przepływ Danych

1. **Użytkownik** wysyła zapytanie w języku naturalnym
2. **LangChain Agent** przetwarza zapytanie
3. **Google Gemini AI** analizuje intencje użytkownika
4. **Tools** wykonują odpowiednie akcje
5. **Todoist API** synchronizuje dane z chmurą

## 🤖 Agent AI (LangChain)

### Konfiguracja Agenta

```python
# Tworzenie agenta z narzędziami
agent = create_agent(
    model=llm,                    # Model AI (Google Gemini)
    tools=tools,                  # Lista dostępnych narzędzi
    system_prompt=system_prompt   # Instrukcje systemowe
)
```

### Parametry Agenta

| Parametr | Typ | Opis | Wymagany |
|----------|-----|------|----------|
| `model` | `BaseChatModel` | Model AI do użycia | ✅ |
| `tools` | `List[BaseTool]` | Lista narzędzi | ✅ |
| `system_prompt` | `str` | Instrukcje dla AI | ✅ |

### Prompt Systemowy

```python
system_prompt = "Jesteś pomocnym asystentem, który może odpowiadać na pytania i pomagać w wykonywaniu zadań."
```

**Możliwe rozszerzenia:**

```python
system_prompt = """
Jesteś inteligentnym asystentem do zarządzania zadaniami.

Twoje możliwości:
- Dodawanie nowych zadań do Todoist
- Pobieranie listy zadań
- Oznaczanie zadań jako ukończone
- Organizowanie zadań według priorytetów

Zawsze odpowiadaj w języku polskim i bądź pomocny.
"""
```

## 🛠️ Narzędzia (Tools)

### 1. `add_task` - Dodawanie Zadań

#### Sygnatura Funkcji

```python
@tool
def add_task(task: str, description: str = None) -> None:
    """Dodaje nowe zadanie do listy zadań użytkownika. Użyj tego, gdy użytkownik chce dodać lub utworzyć zadanie."""
```

#### Parametry

| Parametr | Typ | Opis | Wymagany | Domyślna |
|----------|-----|------|----------|----------|
| `task` | `str` | Treść zadania | ✅ | - |
| `description` | `str` | Opis zadania | ❌ | `None` |

#### Przykłady Użycia

```python
# Podstawowe dodanie zadania
add_task("Kupić mleko")

# Zadanie z opisem
add_task("Przygotować prezentację", "Prezentacja dla zespołu o nowych funkcjach")

# Zadanie z długim opisem
add_task(
    "Zaplanować wakacje", 
    "Sprawdzić ceny lotów, zarezerwować hotel, przygotować listę rzeczy do spakowania"
)
```

#### Odpowiedzi AI

**Wejście:** "Dodaj zadanie: 'kupić mleko'"
**Wyjście:** "Zadanie kupić mleko dodane"

**Wejście:** "Dodaj zadanie: 'Przygotować raport' z opisem 'Miesięczny raport sprzedaży'"
**Wyjście:** "Zadanie Przygotować raport dodane"

### 2. `edit_task` - Edycja Zadań

#### Sygnatura Funkcji

```python
@tool
def edit_task(task_id_or_content: str, new_content: str = None, new_description: str = None) -> str:
    """Edytuje istniejące zadanie. Użyj tego, gdy użytkownik chce zmodyfikować zadanie."""
```

#### Parametry

| Parametr | Typ | Opis | Wymagany | Domyślna |
|----------|-----|------|----------|----------|
| `task_id_or_content` | `str` | ID zadania lub nazwa zadania do edycji | ✅ | - |
| `new_content` | `str` | Nowa treść zadania | ❌ | `None` |
| `new_description` | `str` | Nowy opis zadania | ❌ | `None` |

#### Przykłady Użycia

```python
# Edycja treści zadania
edit_task("kupić mleko", "kupić 2 litry mleka")

# Edycja opisu zadania
edit_task("kupić mleko", new_description="Pamiętaj o mleku 3,2%")

# Edycja treści i opisu
edit_task("kupić mleko", "kupić 2 litry mleka", "Pamiętaj o mleku 3,2%")
```

#### Odpowiedzi AI

**Wejście:** "Edytuj zadanie 'kupić mleko' na 'kupić 2 litry mleka'"
**Wyjście:** "Zadanie 'kupić mleko' zostało pomyślnie zaktualizowane."

### 3. `complete_task` - Oznaczanie jako Ukończone

#### Sygnatura Funkcji

```python
@tool
def complete_task(task_id: str) -> str:
    """Oznacza zadanie jako ukończone. Użyj tego narzędzia, gdy użytkownik chce oznaczyć zadanie jako ukończone."""
```

#### Parametry

| Parametr | Typ | Opis | Wymagany | Domyślna |
|----------|-----|------|----------|----------|
| `task_id` | `str` | ID zadania lub nazwa zadania do oznaczenia jako ukończone | ✅ | - |

#### Przykłady Użycia

```python
# Oznaczenie zadania jako ukończone
complete_task("kupić mleko")

# Oznaczenie zadania po ID
complete_task("1234567890")
```

#### Odpowiedzi AI

**Wejście:** "Oznacz zadanie 'kupić mleko' jako ukończone"
**Wyjście:** "Zadanie 'kupić mleko' zostało oznaczone jako ukończone."

### 4. `get_tasks` - Pobieranie Listy Zadań

#### Sygnatura Funkcji

```python
@tool
def get_tasks() -> str:
    """Pobiera i zwraca listę wszystkich zadań użytkownika."""
```

#### Parametry

Brak parametrów - funkcja pobiera wszystkie zadania.

#### Przykłady Użycia

```python
# Pobranie wszystkich zadań
tasks = get_tasks()
```

#### Odpowiedzi AI

**Wejście:** "Pokaż moje zadania"
**Wyjście:** [Lista wszystkich zadań z Todoist]

### 5. Rozszerzanie Narzędzi

#### Przykład: Pobieranie Zadań

```python
@tool
def get_tasks() -> str:
    """Pobiera listę wszystkich zadań użytkownika."""
    try:
        tasks = api.get_tasks()
        if not tasks:
            return "Nie masz żadnych zadań."
        
        task_list = []
        for task in tasks[:10]:  # Pokaż pierwsze 10 zadań
            status = "✅" if task.is_completed else "⏳"
            task_list.append(f"{status} {task.content}")
        
        return f"Twoje zadania:\n" + "\n".join(task_list)
    except Exception as e:
        return f"Błąd podczas pobierania zadań: {str(e)}"
```

#### Przykład: Oznaczanie jako Ukończone

```python
@tool
def complete_task(task_content: str) -> str:
    """Oznacza zadanie jako ukończone na podstawie treści."""
    try:
        tasks = api.get_tasks()
        for task in tasks:
            if task_content.lower() in task.content.lower():
                api.close_task(task.id)
                return f"Zadanie '{task.content}' zostało oznaczone jako ukończone."
        
        return f"Nie znaleziono zadania zawierającego '{task_content}'."
    except Exception as e:
        return f"Błąd podczas oznaczania zadania: {str(e)}"
```

#### Przykład: Wyszukiwanie Zadań

```python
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
            return f"Nie znaleziono zadań zawierających '{query}'."
        
        return f"Znalezione zadania:\n" + "\n".join(matching_tasks)
    except Exception as e:
        return f"Błąd podczas wyszukiwania: {str(e)}"
```

## 🔌 Integracja z Todoist API

### Konfiguracja

```python
from todoist_api_python.api import TodoistAPI

# Inicjalizacja API
api = TodoistAPI(TODO_API_KEY)
```

### Dostępne Metody Todoist API

#### Podstawowe Operacje

```python
# Dodawanie zadania
task = api.add_task(content="Treść zadania", description="Opis")

# Pobieranie zadań
tasks = api.get_tasks()

# Oznaczanie jako ukończone
api.close_task(task_id)

# Usuwanie zadania
api.delete_task(task_id)
```

#### Zaawansowane Operacje

```python
# Pobieranie projektów
projects = api.get_projects()

# Dodawanie zadania do konkretnego projektu
task = api.add_task(
    content="Zadanie", 
    project_id="project_id_here"
)

# Ustawianie priorytetu
task = api.add_task(
    content="Pilne zadanie",
    priority=4  # 1-4, gdzie 4 to najwyższy priorytet
)

# Ustawianie terminu
from datetime import datetime, timedelta
due_date = datetime.now() + timedelta(days=1)

task = api.add_task(
    content="Zadanie na jutro",
    due_date=due_date
)
```

## 🧠 Model AI (Google Gemini)

### Konfiguracja

```python
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",    # Model do użycia
    api_key=GEMINI_API_KEY,      # Klucz API
    temperature=0.3              # Kreatywność (0.0-1.0)
)
```

### Parametry Modelu

| Parametr | Typ | Opis | Zakres | Domyślna |
|----------|-----|------|--------|----------|
| `model` | `str` | Nazwa modelu | gemini-2.5-flash, gemini-1.5-pro | gemini-2.5-flash |
| `api_key` | `str` | Klucz API Google | - | - |
| `temperature` | `float` | Kreatywność odpowiedzi | 0.0-1.0 | 0.3 |

### Dostępne Modele

| Model | Opis | Użycie |
|-------|------|--------|
| `gemini-2.5-flash` | Szybki, podstawowe zadania | ✅ Zalecany |
| `gemini-1.5-pro` | Zaawansowany, złożone zadania | Dla zaawansowanych przypadków |

## 📝 Format Odpowiedzi

### Struktura Odpowiedzi Agenta

```python
response = agent.invoke({"messages": [("user", user_prompt)]})

# Struktura odpowiedzi:
{
    "messages": [
        HumanMessage(content="Dodaj zadanie: 'kupić mleko'"),
        AIMessage(content="Zadanie kupić mleko dodane")
    ]
}
```

### Dostęp do Treści Odpowiedzi

```python
# Pobranie ostatniej wiadomości AI
ai_response = response["messages"][-1].content
print(ai_response)  # "Zadanie kupić mleko dodane"
```

## 🔄 Cykl Życia Agenta

### 1. Inicjalizacja

```python
# Ładowanie zmiennych środowiskowych
load_dotenv()

# Konfiguracja API
api = TodoistAPI(TODO_API_KEY)
llm = ChatGoogleGenerativeAI(...)

# Definicja narzędzi
@tool
def add_task(...): ...

# Tworzenie agenta
agent = create_agent(model=llm, tools=tools, system_prompt=prompt)
```

### 2. Wykonanie

```python
# Wywołanie agenta
response = agent.invoke({"messages": [("user", user_prompt)]})
```

### 3. Przetwarzanie

1. Agent analizuje zapytanie użytkownika
2. Określa które narzędzie użyć
3. Wywołuje odpowiednie narzędzie
4. Zwraca wynik użytkownikowi

## 🚨 Obsługa Błędów

### Typowe Błędy i Rozwiązania

#### Błąd: "Invalid API key"

```python
# Sprawdź klucze w pliku .env
TODO_API_KEY=poprawny_klucz_todoist
GEMINI_API_KEY=poprawny_klucz_gemini
```

#### Błąd: "Connection timeout"

```python
# Dodaj timeout do konfiguracji
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=GEMINI_API_KEY,
    temperature=0.3,
    request_timeout=30  # 30 sekund timeout
)
```

#### Błąd: "Tool execution failed"

```python
@tool
def add_task(task: str, description: str = None) -> str:
    try:
        result = api.add_task(content=task, description=description)
        return f"Zadanie '{task}' zostało dodane pomyślnie."
    except Exception as e:
        return f"Błąd podczas dodawania zadania: {str(e)}"
```

## 📊 Monitoring i Logowanie

### Podstawowe Logowanie

```python
import logging

# Konfiguracja logowania
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@tool
def add_task(task: str, description: str = None) -> str:
    logging.info(f"Próba dodania zadania: {task}")
    try:
        result = api.add_task(content=task, description=description)
        logging.info(f"Zadanie dodane pomyślnie: {result}")
        return f"Zadanie '{task}' zostało dodane."
    except Exception as e:
        logging.error(f"Błąd podczas dodawania zadania: {e}")
        return f"Błąd: {str(e)}"
```

### Monitoring Wydajności

```python
import time

@tool
def add_task(task: str, description: str = None) -> str:
    start_time = time.time()
    
    try:
        result = api.add_task(content=task, description=description)
        execution_time = time.time() - start_time
        
        logging.info(f"Zadanie dodane w {execution_time:.2f}s")
        return f"Zadanie '{task}' zostało dodane."
    except Exception as e:
        execution_time = time.time() - start_time
        logging.error(f"Błąd po {execution_time:.2f}s: {e}")
        return f"Błąd: {str(e)}"
```

---

**Następny krok:** Przejdź do [PRZYKLADY.md](PRZYKLADY.md) aby zobaczyć przykłady użycia.
