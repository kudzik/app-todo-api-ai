# =============================================================================
# PROJEKT TODO API Z WYKORZYSTANIEM AI (GEMINI)
# =============================================================================
# Ten skrypt demonstruje jak używać Google Gemini AI do generowania odpowiedzi
# w aplikacji TODO. Pokazuje podstawy pracy z LangChain i zmiennymi środowiskowymi.
#
# AUTOR: Artur Kud
# DATA: 2025
# WERSJA: 1.0.0
# =============================================================================

import os

# Biblioteka do ładowania zmiennych środowiskowych z pliku .env
# Pozwala na bezpieczne przechowywanie kluczy API w pliku .env
from dotenv import load_dotenv

# Import nowego API agentów z LangChain 1.0
# create_agent - nowa funkcja do tworzenia agentów AI
from langchain.agents import create_agent

# tool - dekorator do definiowania narzędzi (tools) dla agenta
from langchain.tools import tool

# HumanMessage - klasa reprezentująca wiadomości od użytkownika
from langchain_core.messages import HumanMessage

# Import komponentów LangChain do budowania łańcuchów AI
# ChatGoogleGenerativeAI - integracja z Google Gemini AI
from langchain_google_genai import ChatGoogleGenerativeAI

# TodoistAPI - integracja z API Todoist do zarządzania zadaniami
from todoist_api_python.api import TodoistAPI

# =============================================================================
# KONFIGURACJA I INICJALIZACJA
# =============================================================================

# Ładowanie zmiennych środowiskowych z pliku .env
# Plik .env zawiera klucze API, które nie powinny być w kodzie
load_dotenv()

# Pobieranie kluczy API ze zmiennych środowiskowych
TODO_API_KEY = os.getenv("TODO_API_KEY")  # Klucz API Todoist
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Klucz API Google Gemini

# Sprawdzanie czy klucze API są dostępne
# Jeśli brak klucza, aplikacja nie może działać
if not TODO_API_KEY:
    raise ValueError("Brak zmiennej środowiskowej: TODO_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Brak zmiennej środowiskowej: GEMINI_API_KEY")

# Inicjalizacja API Todoist
# Tworzy obiekt do komunikacji z serwisem Todoist
api = TodoistAPI(TODO_API_KEY)

# Konfiguracja modelu AI (Google Gemini)
# model - nazwa modelu AI do użycia
# api_key - klucz autoryzacji
# temperature - kreatywność odpowiedzi (0.0-1.0, gdzie 0.3 = umiarkowana kreatywność)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",  # Szybki model Gemini
    api_key=GEMINI_API_KEY,  # Klucz API Google
    temperature=0.3,  # Umiarkowana kreatywność
)


# =============================================================================
# NARZĘDZIA (TOOLS) DLA AGENTA AI
# =============================================================================
# Dekorator @tool tworzy narzędzie, które agent może używać
# Docstring funkcji staje się opisem dla AI - dzięki temu wie kiedy użyć narzędzia
# AI automatycznie wybiera odpowiednie narzędzie na podstawie zapytania użytkownika


@tool
def add_task(task: str, description: str = None) -> None:
    """
    Dodaje nowe zadanie do listy zadań użytkownika.
    Użyj tego, gdy użytkownik chce dodać lub utworzyć zadanie.

    Parametry:
    - task (str): Treść zadania do dodania
    - description (str, opcjonalne): Opis zadania

    Przykład użycia przez AI:
    - "Dodaj zadanie: 'kupić mleko'"
    - "Utwórz zadanie: 'Przygotować prezentację' z opisem 'Prezentacja dla zespołu'"
    """
    # Wywołanie API Todoist do dodania zadania
    # api.add_task() zwraca obiekt zadania
    task = api.add_task(content=task, description=description)
    print(f"Zadanie {task} dodane")


@tool
def get_tasks() -> str:
    """
    Pobiera i zwraca listę wszystkich zadań użytkownika.
    Użyj tego narzędzia, gdy użytkownik chce pobrać lub zobaczyć swoją listę zadań.

    Zwraca:
    - Lista wszystkich zadań z Todoist

    Przykład użycia przez AI:
    - "Pokaż moje zadania"
    - "Jakie mam zadania?"
    - "Lista zadań"
    """
    # Pobieranie wszystkich zadań z Todoist API
    # api.get_tasks() zwraca generator stron zadań
    # List comprehension łączy wszystkie strony w jedną listę
    all_tasks = [task for page in api.get_tasks() for task in page]
    return all_tasks


@tool
def edit_task(
    task_id_or_content: str, new_content: str = None, new_description: str = None
) -> str:
    """
    Edytuje istniejące zadanie. Użyj tego, gdy użytkownik chce zmodyfikować zadanie.
    Parametry:
    - task_id: ID zadania do edycji (może być nazwą zadania lub ID)
    - new_content: nowa treść zadania (opcjonalne)
    - new_description: nowy opis zadania (opcjonalne)
    """
    try:
        # Pobierz wszystkie zadania, aby znaleźć zadanie po nazwie lub ID
        all_tasks = [task for page in api.get_tasks() for task in page]

        # Szukaj zadania po ID lub nazwie
        task_to_edit = None
        for task in all_tasks:
            if task.id == task_id_or_content or task.content == task_id_or_content:
                task_to_edit = task
                break

        if not task_to_edit:
            return f"Nie znaleziono zadania o ID lub nazwie: {task_id_or_content}"

        # Przygotuj parametry do aktualizacji
        update_data = {}
        if new_content:
            update_data["content"] = new_content
        if (
            new_description is not None
        ):  # Pozwala na usunięcie opisu (ustawienie na None)
            update_data["description"] = new_description

        if not update_data:
            return "Brak zmian do wprowadzenia. Podaj nową treść lub opis."

        # Aktualizuj zadanie
        api.update_task(task_to_edit.id, **update_data)

        return f"Zadanie '{task_to_edit.content}' zostało pomyślnie zaktualizowane."

    except Exception as e:
        return f"Błąd podczas edycji zadania: {str(e)}"


@tool
def complete_task(task_id: str) -> str:
    """
    Oznacza zadanie jako ukończone. Użyj tego narzędzia, gdy użytkownik chce oznaczyć zadanie jako ukończone.
    Parametry:
    - task_id: ID zadania lub nazwa zadania do oznaczenia jako ukończone
    """
    try:
        # Pobierz wszystkie zadania, aby znaleźć zadanie po nazwie lub ID
        all_tasks = [task for page in api.get_tasks() for task in page]

        # Szukaj zadania po ID lub nazwie
        task_to_complete = None
        for task in all_tasks:
            if task.id == task_id or task.content == task_id:
                task_to_complete = task
                break

        if not task_to_complete:
            return f"Nie znaleziono zadania o ID lub nazwie: {task_id}"

        # Oznacz zadanie jako ukończone
        api.complete_task(task_to_complete.id)
        return f"Zadanie '{task_to_complete.content}' zostało oznaczone jako ukończone."

    except Exception as e:
        return f"Błąd podczas oznaczania zadania jako ukończone: {str(e)}"


# =============================================================================
# KONFIGURACJA AGENTA AI
# =============================================================================

# Lista wszystkich narzędzi dostępnych dla agenta
# Agent AI może używać tylko tych narzędzi, które są tutaj zdefiniowane
tools = [add_task, get_tasks, edit_task, complete_task]


# Prompt systemowy - definiuje rolę i zachowanie AI
# Ten tekst mówi AI jak ma się zachowywać i jakie ma możliwości
system_prompt = "Jesteś pomocnym asystentem, który może odpowiadać na pytania i pomagać w wykonywaniu zadań."

# create_agent() to nowa funkcja w LangChain 1.0, która zastępuje AgentExecutor
# Tworzy agenta AI z określonymi narzędziami i zachowaniem
# Parametry:
# - model: model AI (LLM) do użycia (Google Gemini)
# - tools: lista narzędzi dostępnych dla agenta
# - system_prompt: instrukcje systemowe dla AI
agent = create_agent(
    model=llm,  # Model Google Gemini
    tools=tools,  # Narzędzia dostępne dla agenta
    system_prompt=system_prompt,  # Prompt systemowy definiujący zachowanie
)


# =============================================================================
# GŁÓWNA PĘTLA APLIKACJI - INTERAKTYWNY CHAT
# =============================================================================

# Inicjalizuj listę do przechowywania historii konwersacji
# Historia pozwala AI pamiętać poprzednie wiadomości w konwersacji
conversation_history = []

# Główna pętla aplikacji - działa dopóki użytkownik nie wyjdzie
while True:
    # Pobieranie wiadomości od użytkownika
    user_input = input("\n💬 Twoja wiadomość: ").strip()

    # Sprawdzanie komend wyjścia
    if user_input.lower() in ["exit", "quit", "wyjście"]:
        print("👋 Do widzenia!")
        break

    # Pomijanie pustych wiadomości
    if not user_input:
        continue

    # Dodaj wiadomość użytkownika do historii konwersacji
    # HumanMessage reprezentuje wiadomość od użytkownika
    conversation_history.append(HumanMessage(content=user_input))

    # Wyślij całą historię konwersacji do agenta AI
    # Agent otrzymuje pełny kontekst rozmowy
    response = agent.invoke({"messages": conversation_history})

    # Pobierz ostatnią wiadomość agenta z odpowiedzi
    # response["messages"][-1] to najnowsza wiadomość AI
    ai_message = response["messages"][-1]

    # Dodaj odpowiedź AI do historii konwersacji
    # Dzięki temu AI pamięta co powiedział wcześniej
    conversation_history.append(ai_message)

    # Wyświetl odpowiedź AI użytkownikowi
    print(f"🤖 {ai_message.content}")
