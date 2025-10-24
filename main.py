# =============================================================================
# PROJEKT TODO API Z WYKORZYSTANIEM AI (GEMINI)
# =============================================================================
# Ten skrypt demonstruje jak używać Google Gemini AI do generowania odpowiedzi
# w aplikacji TODO. Pokazuje podstawy pracy z LangChain i zmiennymi środowiskowymi.

import os

# import code
# Biblioteka do ładowania zmiennych środowiskowych z pliku .env
from dotenv import load_dotenv

# Import nowego API agentów z LangChain 1.0
from langchain.agents import create_agent  # Nowa funkcja do tworzenia agentów
from langchain.tools import tool  # Dekorator do definiowania narzędzi (tools)
from langchain_core.messages import HumanMessage

# Import komponentów LangChain do budowania łańcuchów AI
from langchain_google_genai import ChatGoogleGenerativeAI  # Integracja z Google Gemini
from todoist_api_python.api import TodoistAPI

load_dotenv()

TODO_API_KEY = os.getenv("TODO_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


if not TODO_API_KEY:
    raise ValueError("Brak zmiennej środowiskowej: TODO_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Brak zmiennej środowiskowej: GEMINI_API_KEY")

api = TodoistAPI(TODO_API_KEY)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", api_key=GEMINI_API_KEY, temperature=0.3
)


# Dekorator @tool tworzy narzędzie, które agent może używać
# Docstring funkcji staje się opisem dla AI - dzięki temu wie kiedy użyć narzędzia


@tool
# model sam podaje argumenty do funkcji, domysla się po user prompt jaka będzie wartość argumentu task
def add_task(task: str, description: str = None) -> None:
    """Dodaje nowe zadanie do listy zadań użytkownika. Użyj tego, gdy użytkownik chce dodać lub utworzyć zadanie."""
    # print("Wykonuję funkcję add_task")
    # print(f"Dodaję zadanie: {task}")
    task = api.add_task(content=task, description=description)
    print(f"Zadanie {task} dodane")


@tool
def get_tasks() -> str:
    """Użyj tego narzędzia, gdy użytkownik chce pobrać lub zobaczyć swoją listę zadań."""

    # print(all_tasks)

    all_tasks = [task for page in api.get_tasks() for task in page]
    return all_tasks


# edycja zadania po nazwie


# Lista wszystkich narzędzi dostępnych dla agenta
tools = [add_task, get_tasks, edit_task]


# Prompt systemowy - definiuje rolę i zachowanie AI
system_prompt = "Jesteś pomocnym asystentem, który może odpowiadać na pytania i pomagać w wykonywaniu zadań."
# Prompt użytkownika - pytanie które zadajemy AI

# user_prompt = "Dodaj zadanie: 'Zrobić zakupy'"
user_prompt = "Dodaj zadanie: 'kupić mleko'"


# create_agent() to nowa funkcja w LangChain 1.0, która zastępuje AgentExecutor
# Parametry:
# - model: model AI (LLM) do użycia
# - tools: lista narzędzi dostępnych dla agenta
# - system_prompt: instrukcje systemowe dla AI
agent = create_agent(
    model=llm,  # Model Google Gemini
    tools=tools,  # Narzędzia dostępne dla agenta
    system_prompt=system_prompt,  # Prompt systemowy definiujący zachowanie
)


# invoke() uruchamia agenta z danymi wejściowymi
# Nowe API wymaga słownika z kluczem "messages" zawierającym listę wiadomości
# response = agent.invoke({"messages": [("user", user_prompt)]})
# print("\n=== ODPOWIEDŹ AGENTA ===")
# print(response["messages"][-1].content)

# Inicjalizuj listę do przechowywania historii
conversation_history = []

while True:
    user_input = input("\n💬 Twoja wiadomość: ").strip()
    if user_input.lower() in ["exit", "quit", "wyjście"]:
        print("👋 Do widzenia!")
        break
    if not user_input:
        continue

    # Dodaj wiadomość użytkownika do historii
    conversation_history.append(HumanMessage(content=user_input))

    # Wyślij całą historię do agenta
    response = agent.invoke({"messages": conversation_history})

    # Pobierz ostatnią wiadomość agenta
    ai_message = response["messages"][-1]

    # Dodaj odpowiedź do historii
    conversation_history.append(ai_message)

    print(f"🤖 {ai_message.content}")

    # print("=== HISTORIA ===")
    # print(conversation_history)

    # code.interact(local=locals())
