# 🛠️ Instrukcja Instalacji i Konfiguracji

Szczegółowy przewodnik instalacji i konfiguracji projektu TODO API z AI.

## 📋 Wymagania Systemowe

### System Operacyjny

- **Linux** (Ubuntu 20.04+, Debian 10+)
- **macOS** (10.15+)
- **Windows** (10/11 z WSL2)

### Oprogramowanie

- **Python 3.12+** (zalecane 3.12.0)
- **Git** (dla klonowania repozytorium)
- **Połączenie internetowe** (dla pobierania pakietów i API)

## 🚀 Instalacja Krok po Kroku

### Krok 1: Przygotowanie Środowiska

#### Linux/macOS

```bash
# Aktualizacja systemu
sudo apt update && sudo apt upgrade -y  # Ubuntu/Debian
# lub
brew update && brew upgrade           # macOS z Homebrew

# Sprawdzenie wersji Python
python3 --version
# Powinno pokazać: Python 3.12.x
```

#### Windows (WSL2)

```bash
# W PowerShell jako Administrator
wsl --install
# Restart komputera, następnie:
wsl --set-default-version 2
```

### Krok 2: Klonowanie Repozytorium

```bash
# Przejdź do katalogu gdzie chcesz umieścić projekt
cd ~/projekty  # lub inny katalog

# Sklonuj repozytorium
git clone <url-repozytorium> app-todo-api-ai
cd app-todo-api-ai
```

### Krok 3: Tworzenie Środowiska Wirtualnego

```bash
# Utwórz środowisko wirtualne
python3 -m venv .venv

# Aktywuj środowisko wirtualne
# Linux/macOS:
source .venv/bin/activate

# Windows:
.venv\Scripts\activate

# Sprawdź czy środowisko jest aktywne
which python  # Linux/macOS
where python  # Windows
```

### Krok 4: Instalacja Zależności

```bash
# Upewnij się, że środowisko wirtualne jest aktywne
# (powinieneś widzieć (.venv) w promptcie)

# Zainstaluj pakiety z requirements.txt
pip install -r requirements.txt

# Sprawdź instalację
pip list | grep langchain
```

### Krok 5: Konfiguracja Zmiennych Środowiskowych

#### 5.1. Pobieranie Kluczy API

##### Todoist API Key

1. Przejdź do [Todoist](https://todoist.com)
2. Zaloguj się do swojego konta
3. Przejdź do **Settings** → **Integrations** → **API token**
4. Kliknij **"Copy API token"**
5. Zapisz token w bezpiecznym miejscu

##### Google Gemini API Key

1. Przejdź do [Google AI Studio](https://aistudio.google.com/app/api-keys)
2. Zaloguj się kontem Google
3. Kliknij **"Create API Key"**
4. Wybierz projekt lub utwórz nowy
5. Skopiuj wygenerowany klucz API

#### 5.2. Konfiguracja Pliku .env

```bash
# Skopiuj plik przykładowy
cp env.example .env

# Edytuj plik .env
nano .env  # lub vim, code, notepad++
```

**Zawartość pliku .env:**

```env
TODO_API_KEY=twój_prawdziwy_klucz_todoist
GEMINI_API_KEY=twój_prawdziwy_klucz_gemini
```

### Krok 6: Test Instalacji

```bash
# Uruchom test podstawowy
python main.py

# Oczekiwany wynik:
# === ODPOWIEDŹ AGENTA ===
# [Odpowiedź AI z informacją o dodanym zadaniu]
```

## 🔧 Rozwiązywanie Problemów

### Problem: "python3: command not found"

**Rozwiązanie:**

```bash
# Ubuntu/Debian
sudo apt install python3 python3-pip python3-venv

# macOS
brew install python3

# Sprawdź instalację
python3 --version
```

### Problem: "pip: command not found"

**Rozwiązanie:**

```bash
# Ubuntu/Debian
sudo apt install python3-pip

# macOS
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python3 get-pip.py
```

### Problem: "ModuleNotFoundError: No module named 'langchain'"

**Rozwiązanie:**

```bash
# Sprawdź czy środowisko wirtualne jest aktywne
which python

# Jeśli nie, aktywuj ponownie
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate    # Windows

# Zainstaluj pakiety ponownie
pip install -r requirements.txt
```

### Problem: "Brak zmiennej środowiskowej"

**Rozwiązanie:**

```bash
# Sprawdź czy plik .env istnieje
ls -la .env

# Sprawdź zawartość pliku
cat .env

# Upewnij się, że nie ma spacji wokół znaku =
# BŁĘDNIE: TODO_API_KEY = klucz
# POPRAWNIE: TODO_API_KEY=klucz
```

### Problem: "API Error: Invalid API key"

**Rozwiązanie:**

1. Sprawdź poprawność kluczy w pliku `.env`
2. Upewnij się, że klucze nie zawierają spacji
3. Sprawdź czy klucze nie wygasły
4. Wygeneruj nowe klucze API jeśli potrzeba

## 🧪 Testowanie Konfiguracji

### Test 1: Sprawdzenie Środowiska

```bash
# Sprawdź wersję Python
python --version

# Sprawdź zainstalowane pakiety
pip list

# Sprawdź zmienne środowiskowe
python -c "import os; print('TODO_API_KEY:', bool(os.getenv('TODO_API_KEY')))"
```

### Test 2: Test Połączenia z API

```bash
# Test Todoist API
python -c "
from todoist_api_python.api import TodoistAPI
import os
from dotenv import load_dotenv
load_dotenv()
api = TodoistAPI(os.getenv('TODO_API_KEY'))
print('Todoist API: OK')
"

# Test Gemini API
python -c "
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()
llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash', api_key=os.getenv('GEMINI_API_KEY'))
print('Gemini API: OK')
"
```

### Test 3: Pełny Test Aplikacji

```bash
# Uruchom aplikację
python main.py

# Oczekiwany wynik:
# === ODPOWIEDŹ AGENTA ===
# Zadanie kupić mleko dodane
```

## 📁 Struktura Projektu Po Instalacji

```text
app-todo-api-ai/
├── .venv/                 # Środowisko wirtualne Python
├── .env                   # Twoje klucze API (NIE commituj!)
├── .env.example           # Przykład konfiguracji
├── .gitignore            # Pliki ignorowane przez Git
├── main.py               # Główny plik aplikacji
├── requirements.txt      # Zależności Python
├── README.md            # Dokumentacja główna
├── docs/                # Dodatkowa dokumentacja
│   ├── INSTALACJA.md    # Ten plik
│   ├── API.md          # Dokumentacja API
│   └── PRZYKLADY.md    # Przykłady użycia
└── requirements.txt     # Lista zależności
```

## 🔄 Aktualizacja Projektu

```bash
# Pobierz najnowsze zmiany
git pull origin main

# Zaktualizuj zależności
pip install -r requirements.txt --upgrade

# Sprawdź czy wszystko działa
python main.py
```

## 🗑️ Odinstalowanie

```bash
# Dezaktywuj środowisko wirtualne
deactivate

# Usuń katalog projektu
rm -rf app-todo-api-ai

# Usuń środowisko wirtualne (opcjonalne)
rm -rf .venv
```

## 📞 Wsparcie

Jeśli napotkasz problemy:

1. **Sprawdź logi błędów** - często zawierają wskazówki
2. **Przejrzyj sekcję "Rozwiązywanie problemów"** powyżej
3. **Sprawdź dokumentację** w folderze `docs/`
4. **Utwórz issue** w repozytorium z opisem problemu

### Przydatne Komendy Diagnostyczne

```bash
# Sprawdź wersje wszystkich komponentów
python --version
pip --version
git --version

# Sprawdź zainstalowane pakiety
pip list | grep -E "(langchain|todoist|google)"

# Sprawdź zmienne środowiskowe
env | grep -E "(TODO|GEMINI)"

# Sprawdź połączenie internetowe
ping google.com
```

---

**Następny krok:** Przejdź do [API.md](API.md) aby poznać dostępne funkcje.
