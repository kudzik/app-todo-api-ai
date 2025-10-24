# 📝 TODO API z AI (Google Gemini)

Inteligentny asystent do zarządzania zadaniami wykorzystujący Google Gemini AI i Todoist API.

## 🚀 Funkcje

- **Inteligentne dodawanie zadań** - AI rozumie naturalny język i tworzy zadania
- **Edycja zadań** - możliwość modyfikacji treści i opisu istniejących zadań
- **Oznaczanie jako ukończone** - inteligentne oznaczanie zadań jako wykonane
- **Pobieranie listy zadań** - wyświetlanie wszystkich zadań użytkownika
- **Integracja z Todoist** - bezpośrednie synchronizowanie z Twoim kontem Todoist
- **Google Gemini AI** - zaawansowane przetwarzanie języka naturalnego
- **LangChain 1.0** - nowoczesne narzędzia do budowania aplikacji AI

## 📋 Wymagania

- Python 3.12+
- Konto Todoist z kluczem API
- Klucz API Google Gemini

## 🛠️ Instalacja

### 1. Sklonuj repozytorium

```bash
git clone <url-repozytorium>
cd app-todo-api-ai
```

### 2. Utwórz środowisko wirtualne

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# lub
.venv\Scripts\activate     # Windows
```

### 3. Zainstaluj zależności

```bash
pip install -r requirements.txt
```

### 4. Skonfiguruj zmienne środowiskowe

```bash
cp .env.example .env
# Edytuj plik .env i dodaj swoje klucze API
```

## ⚙️ Konfiguracja

### Pobieranie kluczy API

#### Todoist API

1. Zaloguj się do [Todoist](https://todoist.com)
2. Przejdź do **Settings** → **Integrations** → **API token**
3. Skopiuj token API

#### Google Gemini API

1. Przejdź do [Google AI Studio](https://aistudio.google.com/app/api-keys)
2. Utwórz nowy klucz API
3. Skopiuj klucz API

### Plik .env

```env
TODO_API_KEY=twój_klucz_todoist_tutaj
GEMINI_API_KEY=twój_klucz_gemini_tutaj
```

## 🚀 Uruchomienie

```bash
python main.py
```

## 📖 Przykłady użycia

### Podstawowe dodawanie zadań

```text
💬 Twoja wiadomość: Dodaj zadanie: 'kupić mleko'
🤖 Zadanie kupić mleko dodane
```

### Zadania z opisem

```text
💬 Twoja wiadomość: Dodaj zadanie: 'Przygotować prezentację' z opisem 'Prezentacja dla zespołu o nowych funkcjach'
🤖 Zadanie Przygotować prezentację dodane
```

### Edycja zadań

```text
💬 Twoja wiadomość: Edytuj zadanie 'kupić mleko' na 'kupić 2 litry mleka'
🤖 Zadanie 'kupić mleko' zostało pomyślnie zaktualizowane.
```

### Oznaczanie jako ukończone

```text
💬 Twoja wiadomość: Oznacz zadanie 'kupić mleko' jako ukończone
🤖 Zadanie 'kupić mleko' zostało oznaczone jako ukończone.
```

### Pobieranie listy zadań

```text
💬 Twoja wiadomość: Pokaż moje zadania
🤖 [Lista wszystkich zadań z Todoist]
```

## 🏗️ Architektura

### Komponenty

- **LangChain 1.0** - framework do budowania aplikacji AI
- **Google Gemini** - model językowy do przetwarzania naturalnego języka
- **Todoist API** - integracja z systemem zarządzania zadaniami
- **Python Tools** - narzędzia do rozszerzania funkcjonalności

### Struktura projektu

```text
app-todo-api-ai/
├── main.py              # Główny plik aplikacji
├── requirements.txt     # Zależności Python
├── .env.example        # Przykład konfiguracji
├── .env                 # Twoje klucze API (nie commituj!)
├── README.md           # Ta dokumentacja
└── docs/               # Dodatkowa dokumentacja
```

## 🔧 Rozszerzanie funkcjonalności

### Dodawanie nowych narzędzi (Tools)

```python
@tool
def get_tasks() -> str:
    """Pobiera listę wszystkich zadań użytkownika."""
    tasks = api.get_tasks()
    return f"Znaleziono {len(tasks)} zadań"

@tool
def complete_task(task_id: str) -> str:
    """Oznacza zadanie jako ukończone."""
    api.close_task(task_id)
    return f"Zadanie {task_id} zostało ukończone"
```

### Modyfikacja promptu systemowego

```python
system_prompt = """
Jesteś inteligentnym asystentem do zarządzania zadaniami.
Możesz:
- Dodawać nowe zadania
- Pobierać listę zadań
- Oznaczać zadania jako ukończone
- Organizować zadania według priorytetów
"""
```

## 🐛 Rozwiązywanie problemów

### Błąd: "Brak zmiennej środowiskowej"

- Sprawdź czy plik `.env` istnieje
- Upewnij się, że klucze API są poprawnie ustawione
- Sprawdź czy nie ma dodatkowych spacji w pliku `.env`

### Błąd: "ImportError: cannot import name"

- Upewnij się, że używasz LangChain 1.0+
- Sprawdź czy wszystkie pakiety są zainstalowane: `pip install -r requirements.txt`

### Błąd połączenia z API

- Sprawdź poprawność kluczy API
- Upewnij się, że masz połączenie z internetem
- Sprawdź czy klucze API nie wygasły

## 📚 Dokumentacja API

### Funkcje dostępne dla AI

#### `add_task(task: str, description: str = None)`

Dodaje nowe zadanie do Todoist.

**Parametry:**

- `task` (str): Treść zadania
- `description` (str, opcjonalne): Opis zadania

**Przykład:**

```python
add_task("Kupić mleko", "Pamiętaj o mleku 3,2%")
```

## 🤝 Współtworzenie

1. Forkuj repozytorium
2. Utwórz branch dla nowej funkcji (`git checkout -b feature/nowa-funkcja`)
3. Commit zmiany (`git commit -am 'Dodaj nową funkcję'`)
4. Push do brancha (`git push origin feature/nowa-funkcja`)
5. Utwórz Pull Request

## 📄 Licencja

Ten projekt jest udostępniony na licencji MIT. Zobacz plik `LICENSE` dla szczegółów.

## 🆘 Wsparcie

Jeśli masz pytania lub problemy:

1. Sprawdź sekcję "Rozwiązywanie problemów"
2. Przejrzyj dokumentację w folderze `docs/`
3. Utwórz issue w repozytorium

## 🔄 Historia wersji

### v1.1.0

- ✅ Dodana funkcja edycji zadań
- ✅ Dodana funkcja oznaczania zadań jako ukończone
- ✅ Ulepszone komentarze w kodzie
- ✅ Zaktualizowana dokumentacja

### v1.0.0

- Podstawowa integracja z Todoist API
- Wsparcie dla Google Gemini AI
- LangChain 1.0 compatibility
- Funkcja dodawania zadań

---

**Autor:** Artur Kud
**Data utworzenia:** 2025  
**Ostatnia aktualizacja:** 2025
