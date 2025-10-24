# Wprowadzenie

## 📝 Wprowadzenie do Agenta AI

[app.todoist.com](https://app.todoist.com/)

---

### **Cel Aplikacji**

* **Cel:** Zbudowanie agenta AI, który pełni rolę **agenta zarządzania zadaniami** (Todoist).
* **Interfejs:** Aplikacja działa w **interfejsie wiersza poleceń (CLI)**, ale główną ideą jest pokazanie **podstawowej koncepcji i logiki** budowania agentów, niezależnie od późniejszego interfejsu (który może być zmieniony na interfejs webowy lub GUI).

---

### **Demonstracja Działania Aplikacji**

Aplikacja jest już uruchomiona i pokazuje swoje możliwości:

1. **Powitanie:** Po uruchomieniu, użytkownik otrzymuje powitanie informujące, że jest to **Agent Zarządzania Zadania Todoist**.
2. **Dodawanie Zadań:** Użytkownik może dodawać nowe zadania, używając **języka naturalnego** (np. *„Dodaj mi zadanie utworzenia konta listy rzeczy do zrobienia”*).
    * Agent **rozumie cel** i tworzy zadanie (*„Utwórz konto Todoist”*) w zewnętrznej aplikacji do zarządzania zadaniami **Todoist**.
3. **Wyświetlanie Zadań:** Agent może **pokazać wszystkie zadania** (np. *„Chcę zobaczyć wszystkie zadania”*), prezentując je z podziałem na różne kategorie/projekty (np. Skrzynka Odbiorcza, Praca, Grupa FB).
4. **Interakcja:** Użytkownik może **rozmawiać** z agentem na temat swoich zadań (dodawanie, pokazywanie, z możliwością dodawania kolejnych funkcji w przyszłości).

---

### **Kluczowa Koncepcja: Agent AI**

**Agent AI** to aplikacja, która ma zintegrowany **LLM** (Large Language Model – Duży Model Językowy), taki jak Gemini, GPT lub inne.

* **Rola LLM:**
  * Umożliwia użytkownikowi **rozmowę** z aplikacją.
  * Co ważniejsze, pozwala LLM na **wykonywanie funkcji** w programie.
* **Działanie Agentury (Uzasadnianie):**
    1. Użytkownik wysyła polecenie (np. *„Dodaj mi zadanie”*).
    2. LLM **uzasadnia** (analizuje cel użytkownika).
    3. Na podstawie uzasadnienia, LLM **wie, jaką funkcję wykonać** (np. znajduje funkcję `def add_task`).
    4. LLM **uruchamia tę funkcję**, wykorzystując jej **docstring** (opis funkcji) do zrozumienia jej działania.
    5. Wynik działania funkcji jest **wysyłany z powrotem do użytkownika**.

**Podsumowując:** Agent AI jest jak **pomocnik** dla użytkowników, który za pomocą LLM rozumie ich język naturalny i potrafi **wykonywać określone czynności** (funkcje) na dany temat.

---

## 📝 Konfiguracja Środowiska dla Agenta AI

---

### **Cztery Kroki Konfiguracji**

Celem było przygotowanie środowiska przed rozpoczęciem kodowania agenta AI. Wykonane zostały cztery główne kroki:

1. **Utworzenie Projektu PyCharm:** Założenie nowego projektu (lub użycie innego IDE).
2. **Instalacja Bibliotek:** Instalacja wymaganych pakietów za pomocą pliku `requirements.txt`.
3. **Utworzenie Klucza API Todoist.**
4. **Utworzenie Klucza API Gemini (Google).**

---

### **Szczegóły Wykonania**

#### 1\. Instalacja Bibliotek

* **Metoda:** Zamiast używać `pip install` dla każdej biblioteki z osobna, zastosowano plik **`requirements.txt`**.
* **Procedura:**
  * Pobrano plik `requirements.txt` i wklejono go do katalogu głównego projektu.
  * W terminalu wykonano polecenie:

```bash
pip install -r requirements.txt
```

* **Cel `requirements.txt`:** Służy do przenoszenia wymagań bibliotecznych między różnymi środowiskami (np. od dewelopera do dewelopera lub na serwer).

#### 2\. Konfiguracja Kluczy API

Utworzono plik **`.env`** w katalogu głównym projektu, aby bezpiecznie przechowywać klucze API.

* **Plik `.env`:** Jest to standardowa i bezpieczniejsza praktyka niż umieszczanie kluczy bezpośrednio w kodzie Pythona (np. w przyszłym `main.py`). Skrypt odczyta te klucze dynamicznie podczas uruchamiania.

* **Todoist API Key**

1. Zalogowano się do [Todoist](https://app.todoist.com/) (w przeglądarce lub aplikacji).
2. Przejście do: `Profil` $\rightarrow$ `Ustawienia` $\rightarrow$ `Integracje` $\rightarrow$ `Deweloper`.
3. Wygenerowano i skopiowano nowy klucz API.
4. Dodano klucz do pliku `.env` w formacie:

```text
TODO_API_KEY=<skopiowany klucz>
```

*(Uwaga: bez spacji i cudzysłowów wokół wartości klucza).*

* **Gemini API Key**

1. Użyto linku z zasobów wykładu, aby przejść do strony Gemini API.
2. Wybrano/utworzono projekt i wygenerowano klucz API.
3. Dodano klucz do pliku `.env` w nowej linii w formacie:

```text
GEMINI_API_KEY=<skopiowany klucz>
```

  *(Uwaga: bez spacji i cudzysłowów wokół wartości klucza).*

---

## 📝 Inicjalizacja i Ładowanie Kluczy API

---

### **Cel**

Przygotowanie pliku głównego skryptu (`main.py`) i bezpieczne załadowanie wcześniej skonfigurowanych kluczy API (Todoist i Gemini) z pliku `.env`.

### **Kroki Wykonane w `main.py`**

#### 1\. Utworzenie Pliku

* Utworzono nowy plik Pythona o nazwie **`main.py`** w katalogu głównym projektu.

#### 2\. Załadowanie Zmiennych Środowiskowych

Aby uzyskać dostęp do kluczy API zapisanych w pliku `.env`, użyto biblioteki `dotenv`.

* **Importy:**

    ```python
    from dotenv import load_dotenv
    import os
    ```

* **Ładowanie Pliku `.env`:**

    ```python
    load_dotenv()
    ```

    Ta funkcja wczytuje zmienne z pliku `.env` do środowiska.

#### 3\. Pobranie Kluczy API

Użyto modułu `os` do odczytu zmiennych środowiskowych po ich załadowaniu.

* **Pobranie Klucza Todoist:**

    ```python
    TODO_API_KEY = os.getenv("TODO_API_KEY")
    ```

    *Klucz ten jest niezbędny, aby nasz program (`main.py`) mógł komunikować się z aplikacją Todoist za pomocą API i zarządzać zadaniami (np. dodawać je).*
* **Pobranie Klucza Gemini:**

    ```python
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    ```

#### 4\. Weryfikacja

Przeprowadzono testowe wyświetlenie kluczy, aby potwierdzić, że skrypt pomyślnie je odczytał.

### **Podsumowanie Bezpieczeństwa**

* Klucze API **nie są przechowywane bezpośrednio** w skrypcie Pythona (`main.py`).
* Dzięki temu, w przypadku udostępniania kodu (np. na GitHub), **klucze API są bezpieczne**, ponieważ są ładowane dynamicznie z pliku `.env`, który nie jest dołączany do kodu źródłowego.

---

## 📝Podstawowa Konwersacyjna AI z LangChain

---

### **Cel**

Stworzenie ogólnej, konwersacyjnej sztucznej inteligencji, która komunikuje się z modelem LLM (Gemini) za pomocą biblioteki **LangChain**, zanim zostanie wyspecjalizowana jako agent zarządzania zadaniami Todoist.

### **Kluczowe Komponenty LangChain**

Zainicjowano i zaimportowano następujące elementy z LangChain:

* **`ChatGoogleGenerativeAI`** (z `langchain_google_genai`): Klasa do interakcji z modelem Gemini.
* **`HumanMessage`**, **`AIMessage`** (z `langchain_core.messages`): Typy wiadomości używane w czacie.
* **`StrOutputParser`** (z `langchain_core.output_parsers`): Służy do konwersji surowej odpowiedzi LLM na prosty ciąg znaków (`str`).
* **`ChatPromptTemplate`** (z `langchain_core.prompts`): Szablon do konstruowania monitu (promptu) wysyłanego do LLM.

---

### **Implementacja Kodu w `main.py`**

#### 1\. Inicjalizacja Modelu LLM

Zainicjowano model **Gemini-2.5-flash** z ustawieniami dostosowanymi do aplikacji agenta:

```python
# Inicjalizacja modelu
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=GEMINI_API_KEY, # Załadowany z .env
    temperature=0.3 # Niski poziom kreatywności (deterministyczny, dobry dla zadań)
)
```

#### 2\. Definicja Monitów (Promptów)

Użyto zmiennych, aby zdefiniować **monit systemowy** (instrukcja dla AI) i **wejście użytkownika** (pytanie/zadanie):

* **Monit Systemowy (`system_prompt`):** Podstawowa instrukcja dla agenta (np. "Jesteś pomocnym asystentem. Pomożesz użytkownikowi w wykonywaniu zadań.").
* **Monit Użytkownika (`user_input`):** Treść wiadomości od użytkownika (np. "Powiedz mi, jak najlepiej zarządzać swoim czasem.").

#### 3\. Tworzenie Szablonu Monitu

Zbudowano szablon monitu czatu, który łączy instrukcje systemowe i zapytanie użytkownika, zanim zostaną wysłane do LLM:

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("user", "{user_input}") # dynamiczne pole do wstrzyknięcia wejścia
])
```

#### 4\. Konstruowanie Łańcucha LangChain

Utworzono **Łańcuch (Chain)**, który jest sekwencją operacji połączonych operatorem potoku (`|`).

* **Sekwencja:** `prompt` $\rightarrow$ `llm` $\rightarrow$ `StrOutputParser`
* **Definicja łańcucha:**

    ```python
    chain = prompt | llm | StrOutputParser()
    ```

#### 5\. Wywołanie Łańcucha

Uruchomiono łańcuch, przekazując dane wejściowe w postaci słownika, gdzie klucz `{user_input}` jest mapowany na zmienną `user_input`:

```python
response = chain.invoke({"user_input": user_input})
# Wynik (odpowiedź) jest drukowany.
```

### **Rezultat**

Aplikacja poprawnie zainicjowała model i z powodzeniem przeprowadziła ogólną konwersację, uzyskując sensowną odpowiedź na zapytanie użytkownika. Jest to podstawa do dalszej specjalizacji agenta.

---

## 📝 Przejście z Chatbota na Agenta AI

---

### **Czym Różni Się Agent od Chatbota?**

* **Chatbot:** Otrzymuje zapytanie użytkownika, łączy je z monitem systemowym i generuje odpowiedź werbalną (LLM czatuje).
* **Agent AI:** Oprócz czatowania, potrafi **wykonywać określone funkcje (narzędzia)** w odpowiedzi na intencje użytkownika.

### **Kroki Tworzenia Agenta w LangChain**

Aby umożliwić LLM wykonywanie funkcji, zaimplementowano następujące kroki:

#### 1. Definicja Narzędzia (Tool)

* Utworzono funkcję Pythona (`add_task`).
* Oznaczono ją **dekoratorem `@tool`** (zaimportowanym z `langchain.tools`), co czyni ją **narzędziem** w żargonie LangChain.
* **Kluczowe:** Funkcja musi mieć **docstring** (komentarz w potrójnych cudzysłowach), który **wyjaśnia, co funkcja robi** i **kiedy powinna być użyta** (np. *„Dodaje nowe zadanie do listy zadań użytkownika. Użyj tego, gdy użytkownik chce dodać lub utworzyć zadanie.”*). Docstring jest niezbędny, aby LLM mógł **uzasadnić** i zdecydować, czy wywołać to narzędzie.

#### 2. Rejestracja Narzędzi

* Utworzono **listę `tools`** zawierającą wszystkie zarejestrowane funkcje (obecnie tylko `add_task`).

#### 3. Zastąpienie Łańcucha Agentem

Zamiast standardowego łańcucha (`chain = prompt | llm | parser`), użyto komponentów agenta:

* **`create_openai_tools_agent`** (zaimportowany z `langchain.agents`): Funkcja do tworzenia agenta. Wymaga **LLM**, **listy narzędzi** (`tools`) i **szablonu monitu** (`prompt`).
* Dodano specjalny symbol zastępczy do szablonu monitu: `("placeholder", agents_scratchpad)`. Jest to wymagane, aby agent mógł przechowywać **wiadomości pośrednie** (rozumowanie).
* **`AgentExecutor`** (zaimportowany z `langchain.agents`): Klasa odpowiedzialna za uruchomienie agenta i zarządzanie jego procesem myślowym oraz wywołaniami narzędzi.
  * Wymaga obiektu `agent` i listy `tools`.
  * Ustawienie argumentu **`verbose=True`** spowodowało wyświetlanie pośredniego rozumowania agenta, pokazując jego kroki decyzyjne.

#### 4. Wywołanie Agenta

* Użyto metody **`agent_executor.invoke()`** do przekazania zapytania użytkownika.
* **Testowanie:**
  * **Zapytanie związane z narzędziem** (np. *„Dodaj mi zadanie zakupu mleka”*): Agent prawidłowo wywołał funkcję `add_task` (co potwierdził wydruk `Dodawanie zadania...`).
  * **Zapytanie niezwiązane z narzędziem** (np. *„Jaki jest sens życia?”*): Agent odmówił wykonania funkcji i zamiast tego udzielił odpowiedzi werbalnej (np. *„Nie mogę odpowiedzieć na to pytanie”*), dowodząc, że jest **wyspecjalizowany** i wykonuje funkcje tylko w określonej domenie.

---

## 📝 Przekazywanie Argumentów do Narzędzi 🛠️

---

### **Cel**

Umożliwienie Agentowi AI inteligentnego **wyodrębniania kluczowych informacji** (argumentów, np. treść zadania) z zapytania użytkownika i **przekazywania ich** do odpowiedniej funkcji Pythona (narzędzia).

### **Implementacja Argumentu**

1. **Modyfikacja Funkcji:** Funkcja narzędzia (`add_task`) została zmodyfikowana, aby przyjmowała argument.

    ```python
    @tool
    def add_task(task): # Dodano argument 'task'
        """Dodaje nowe zadanie do listy zadań użytkownika..."""
        print("Edycja zadania...")
        print(f"Zadanie: {task}") # Wyświetlenie przekazanego argumentu
        print("Dodane.")
    ```

2. **Działanie Agenta:**

      * **Zapytanie Użytkownika:** Użytkownik wprowadza: *"Dodaj zadanie kupić mleko."*
      * **Rozumowanie LLM:** Agent (LLM) analizuje zapytanie i na podstawie **docstring** funkcji `add_task` rozumie, że powinien wywołać to narzędzie.
      * **Ekstrakcja Argumentu:** LLM jest wystarczająco **inteligentny**, aby wyodrębnić samą treść zadania (*"kupić mleko"*) z całego zdania.
      * **Wywołanie:** Agent wywołuje funkcję, przekazując wyodrębniony tekst jako wartość argumentu `task`.

### **Rezultat i Kolejny Krok**

* Agent z powodzeniem wykonał funkcję, drukując wyodrębniony argument (np. *"kupić mleko"*).
* Demonstracja ta potwierdziła, że agent jest w stanie **obsługiwać dynamiczne dane wejściowe** i przygotowała grunt pod wysłanie tego argumentu do rzeczywistego API Todoist.

---

## 📝 Implementacja Funkcjonalności Todoist API 🚀

---

### **Cel**

Przejście od prostego drukowania tekstu w funkcji `add_task` do rzeczywistego **dodawania zadań do aplikacji Todoist** za pośrednictwem jej API, z jednoczesnym inteligentnym zarządzaniem argumentami przez Agenta AI.

### **Integracja z API Todoist**

1. **Biblioteka:** Wykorzystano bibliotekę **`todoist-api-python`**.
2. **Inicjalizacja:** Obiekt API został zainicjalizowany za pomocą klucza załadowanego z pliku `.env`:

    ```python
    from todoist_api_python.api import TodoistAPI

    # Inicjalizacja klienta Todoist API
    api = TodoistAPI(TODO_API_KEY) 
    ```

3. **Wykonywanie Zadania:** Wewnątrz funkcji `add_task` użyto metody `add_task()`:

    ```python
    api.add_task(content=task, description=description) 
    ```

    *Dzięki temu, każde wywołanie narzędzia przez Agenta skutkuje dodaniem zadania do skrzynki odbiorczej użytkownika w Todoist.*

---

### **Obsługa Argumentów i Bezpieczeństwo Funkcji**

Kluczowym elementem było dostosowanie funkcji narzędzia (`@tool`) do obsługi dynamicznych argumentów, w tym opcjonalnych pól, takich jak opis.

#### **Wymuszanie Opcjonalności Argumentów**

* **Argument `task` (tytuł zadania):** Agent AI inteligentnie wyodrębnia ten kluczowy ciąg znaków z zapytania użytkownika i przekazuje go jako argument.
* **Argument `description` (opis):** Aby uniknąć błędów i niepożądanego zachowania LLM, argumenty, które nie są obowiązkowe, muszą mieć **wartość domyślną**.
  * **Problem:** Jeśli argument (`description`) jest w funkcji i **nie ma wartości domyślnej**, a użytkownik nie wspomniał o opisie, LLM próbuje go **zgadnąć** i wypełnić.
  * **Rozwiązanie:** Ustawienie wartości domyślnej na `None`.
    <!-- end list -->
    ```python
    @tool
    def add_task(task, description=None): # Ustawienie wartości domyślnej na None
        """..."""
        # ... kod API ...
    ```

    Dzięki `description=None`, jeśli użytkownik nie wspomni o opisie w zapytaniu, Agent AI **nie będzie próbował go zgadywać**, a Todoist otrzyma puste pole opisu, zgodnie z intencją użytkownika.

---

## 📝 Uruchomienie Dynamicznej Konwersacji z Historią (Pętla `while`)

---

### **Dwa Główne Problemy i Ich Rozwiązanie**

W tej części rozwiążemy dwa kluczowe problemy, które uniemożliwiały agentowi płynną i ciągłą interakcję:

#### 1\. Statyczne Dane Wejściowe Użytkownika (Hardcoded Input)

* **Problem:** Zapytanie użytkownika było zakodowane na stałe (`user_input = "..."`), co wymagało edycji kodu po każdym użyciu.
* **Rozwiązanie:** Zastąpienie stałego ciągu znaków funkcją **`input()`**, która dynamicznie pobiera dane wejściowe z terminala.

#### 2\. Brak Historii Rozmowy (Statyczna Komunikacja)

* **Problem:** Agent nie pamiętał poprzednich wiadomości i nie potrafił odpowiadać na pytania kontekstowe (np. po zapytaniu "Czym jest banan?" nie wiedział, do czego odnosi się kolejne pytanie "Jaki jest jego kolor?").
* **Rozwiązanie:** Wdrożenie **mechanizmu historii konwersacji** przy użyciu pętli `while True` oraz dedykowanych klas LangChain.

---

### **Implementacja Ciągłej Konwersacji i Historii**

#### 1\. Pętla Główna i Dynamiczne Wywołanie

* Cały proces interakcji (pobieranie danych, generowanie odpowiedzi) został umieszczony w **nieskończonej pętli `while True`**, aby program działał nieprzerwanie, aż do ręcznego zatrzymania.
* Zmienna `user_input` została zastąpiona **symbolem zastępczym** `{input}` w szablonie monitu (`ChatPromptTemplate.from_messages`), co pozwala LangChain na dynamiczne wstrzykiwanie aktualnych danych.

#### 2\. Zarządzanie Historią (`history`)

* Utworzono pustą listę **`history = []`**, która przechowuje przebieg konwersacji.
* W każdej iteracji pętli `while`:
  * Dodano wiadomość użytkownika: **`history.append(HumanMessage(content=user_input))`**
  * Dodano odpowiedź AI: **`history.append(AIMessage(content=response['output']))`**
  * Użyto specjalnych klas LangChain: **`HumanMessage`** i **`AIMessage`** (zaimportowane z `langchain_core.messages`) do formatowania wiadomości.

#### 3\. Wstrzykiwanie Historii do Agenta

Aby agent mógł korzystać z historii, lista `history` musiała zostać włączona zarówno do szablonu monitu, jak i do wywołania agenta:

* **Modyfikacja Monitu:** Dodano symbol zastępczy **`{history}`** do szablonu monitu (obok monitu systemowego i wejścia użytkownika) przy użyciu klucza `"placeholder"`.
* **Wywołanie Agenta:** Przy wywoływaniu `agent_executor.invoke()`, przekazano listę historii jako część słownika wejściowego:

    ```python
    response = agent_executor.invoke({"input": user_input, "history": history})
    ```

---

## 📝 Dodanie Funkcjonalności Wyświetlania Zadań (Narzędzie `show_tasks`)

---

### **Cel**

Rozszerzenie możliwości Agenta AI poprzez stworzenie drugiego narzędzia – **`show_tasks`** – które pobiera i zwraca listę wszystkich zadań użytkownika z aplikacji Todoist, w odpowiedzi na jego zapytanie.

### **1. Implementacja Narzędzia `show_tasks`**

Dodano nową funkcję opatrzoną dekoratorem `@tool` i szczegółowym `docstring`, który instruuje agenta, kiedy ma jej użyć:

* **Definicja Funkcji:**

    ```python
    @tool
    def show_tasks():
        """Pokaż wszystkie zadania z Todoist. Użyj tego narzędzia, gdy użytkownik chce zobaczyć swoje zadania."""
        # ... kod logiki pobierania zadań ...
    ```

* **Rejestracja:** Funkcja została dodana do listy narzędzi (`tools`), aby Agent Executor mógł ją rozpoznać:

    ```python
    tools = [add_task, show_tasks]
    ```

### **2. Logika Pobierania Danych z Todoist API**

Kod wewnątrz funkcji `show_tasks` został zaimplementowany w celu interakcji z API Todoist:

1. **Pobieranie Zadań:** Użyto metody `get_tasks()` na obiekcie Todoist API, która zwraca listę zadań.

    ```python
    tasks_paginator = todoist.tasks.get_tasks()
    ```

2. **Przetwarzanie Danych:** Wynik z API to lista obiektów `Task`. Agent AI wymaga, aby funkcja zwracała czytelne dane wyjściowe (listę stringów), więc konieczne było iterowanie i ekstrakcja:
      * Utworzono pustą listę `tasks = []`.
      * Przeiterowano przez zadania:

        ```python
        for task_list in tasks_paginator: # Paginator może mieć wiele list
            for task_item in task_list:
                tasks.append(task_item.content) # Ekstrakcja tylko treści (tytułu) zadania
        ```

3. **Zwracanie Wyniku:** Funkcja zwróciła finalną listę tytułów zadań: `return tasks`.

### **3. Ulepszenie Monitu Systemowego (System Prompt)**

Agent początkowo mógł mieć problemy z formatowaniem odpowiedzi lub pytać użytkownika o potwierdzenie. Aby poprawić jego zachowanie, ulepszono instrukcje systemowe:

* **Kontekst:** Monit został zmieniony na wielowierszowy ciąg znaków (potrójne cudzysłowy).
* **Instrukcja dla AI:** Wyraźnie poinformowano Agenta, że może **"pomóc użytkownikowi pokazać istniejące zadania"** i poproszono go, aby **"wydrukował je w formacie listy wypunktowanej"**.

### **Podsumowanie Działania**

Agent AI jest teraz **wielofunkcyjny**:

1. **Dodawanie Zadań:** Używa narzędzia `add_task` do tworzenia zadań w Todoist.
2. **Wyświetlanie Zadań:** Używa narzędzia `get_tasks` do pobierania wszystkich zadań (w tym z projektów) i prezentowania ich użytkownikowi w przejrzystej, wypunktowanej liście.
3. **Edycja Zadań:** Używa narzędzia `edit_task` do modyfikacji treści i opisu istniejących zadań.
4. **Oznaczanie jako Ukończone:** Używa narzędzia `complete_task` do oznaczania zadań jako wykonane.

---

## 📝 Nowoczesne API LangChain 1.0

### **Przejście na LangChain 1.0**

Aplikacja została zaktualizowana do najnowszej wersji LangChain 1.0, która wprowadza nowe API:

#### **Nowe Importy i Funkcje**

```python
# Nowe API agentów w LangChain 1.0
from langchain.agents import create_agent  # Zastępuje AgentExecutor
from langchain.tools import tool  # Dekorator do definiowania narzędzi
from langchain_core.messages import HumanMessage  # Wiadomości użytkownika
```

#### **Nowa Struktura Agenta**

Zamiast starego `AgentExecutor`, używa się nowej funkcji `create_agent`:

```python
# Tworzenie agenta z nowym API
agent = create_agent(
    model=llm,                    # Model Google Gemini
    tools=tools,                 # Lista narzędzi
    system_prompt=system_prompt  # Prompt systemowy
)
```

#### **Nowa Pętla Konwersacji**

Implementacja ciągłej konwersacji z historią:

```python
# Inicjalizacja historii konwersacji
conversation_history = []

while True:
    user_input = input("\n💬 Twoja wiadomość: ").strip()
    
    # Dodanie wiadomości użytkownika do historii
    conversation_history.append(HumanMessage(content=user_input))
    
    # Wywołanie agenta z pełną historią
    response = agent.invoke({"messages": conversation_history})
    
    # Pobranie odpowiedzi AI
    ai_message = response["messages"][-1]
    
    # Dodanie odpowiedzi do historii
    conversation_history.append(ai_message)
    
    print(f"🤖 {ai_message.content}")
```

---

## 📝 Rozszerzone Funkcjonalności

### **Nowe Narzędzia (Tools)**

#### 1. **`edit_task` - Edycja Zadań**

```python
@tool
def edit_task(task_id_or_content: str, new_content: str = None, new_description: str = None) -> str:
    """
    Edytuje istniejące zadanie. Użyj tego, gdy użytkownik chce zmodyfikować zadanie.
    Parametry:
    - task_id_or_content: ID zadania lub nazwa zadania do edycji
    - new_content: nowa treść zadania (opcjonalne)
    - new_description: nowy opis zadania (opcjonalne)
    """
```

**Przykłady użycia:**

* "Edytuj zadanie 'kupić mleko' na 'kupić 2 litry mleka'"
* "Zmień opis zadania 'kupić mleko' na 'Pamiętaj o mleku 3,2%'"

#### 2. **`complete_task` - Oznaczanie jako Ukończone**

```python
@tool
def complete_task(task_id: str) -> str:
    """
    Oznacza zadanie jako ukończone. Użyj tego narzędzia, gdy użytkownik chce oznaczyć zadanie jako ukończone.
    Parametry:
    - task_id: ID zadania lub nazwa zadania do oznaczenia jako ukończone
    """
```

**Przykłady użycia:**

* "Oznacz zadanie 'kupić mleko' jako ukończone"
* "Zakończ zadanie o ID 1234567890"

#### 3. **`get_tasks` - Pobieranie Listy Zadań**

```python
@tool
def get_tasks() -> str:
    """
    Pobiera i zwraca listę wszystkich zadań użytkownika.
    Użyj tego narzędzia, gdy użytkownik chce pobrać lub zobaczyć swoją listę zadań.
    """
```

**Przykłady użycia:**

* "Pokaż moje zadania"
* "Jakie mam zadania?"
* "Lista zadań"

### **Aktualna Lista Narzędzi**

```python
# Lista wszystkich narzędzi dostępnych dla agenta
tools = [add_task, get_tasks, edit_task, complete_task]
```

---

## 📝 Ulepszenia Kodu i Dokumentacji

### **Szczegółowe Komentarze**

Kod został wzbogacony o szczegółowe komentarze dla początkujących programistów:

* **Sekcje kodu** - podzielono na logiczne sekcje z nagłówkami
* **Komentarze inline** - wyjaśniono każdą ważną część kodu
* **Dokumentacja funkcji** - rozszerzono docstringi z przykładami użycia
* **Opis parametrów** - dodano szczegółowe opisy wszystkich parametrów

### **Zaktualizowana Dokumentacja**

* **README.md** - dodano nowe funkcje i przykłady użycia
* **docs/API.md** - rozszerzono o dokumentację nowych funkcji
* **Historia wersji** - zaktualizowano do v1.1.0

### **Obsługa Błędów**

Wszystkie nowe funkcje zawierają obsługę błędów z try-catch:

```python
try:
    # Logika funkcji
    return "Sukces"
except Exception as e:
    return f"Błąd: {str(e)}"
```

---

## 📝 Podsumowanie Aktualnego Stanu

Aplikacja TODO API z AI jest teraz w pełni funkcjonalna z następującymi możliwościami:

1. **Inteligentne dodawanie zadań** - AI rozumie naturalny język
2. **Edycja zadań** - możliwość modyfikacji treści i opisu
3. **Oznaczanie jako ukończone** - inteligentne oznaczanie zadań
4. **Pobieranie listy zadań** - wyświetlanie wszystkich zadań
5. **Nowoczesne API LangChain 1.0** - najnowsze technologie AI
6. **Szczegółowa dokumentacja** - kompletne komentarze i przykłady
7. **Obsługa błędów** - bezpieczne działanie aplikacji

Aplikacja jest gotowa do użycia i dalszego rozwoju!
