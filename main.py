# =============================================================================
# PROJEKT TODO API Z WYKORZYSTANIEM AI (GEMINI)
# =============================================================================
# Ten skrypt demonstruje jak używać Google Gemini AI do generowania odpowiedzi
# w aplikacji TODO. Pokazuje podstawy pracy z LangChain i zmiennymi środowiskowymi.

# =============================================================================
# IMPORT BIBLIOTEK
# =============================================================================
import os  # Biblioteka do pracy z systemem operacyjnym (zmienne środowiskowe)

# Biblioteka do ładowania zmiennych środowiskowych z pliku .env
from dotenv import load_dotenv

# Import komponentów LangChain do budowania łańcuchów AI
from langchain_core.output_parsers import (
    StrOutputParser,  # Parser do formatowania odpowiedzi
)
from langchain_core.prompts import ChatPromptTemplate  # Szablon do tworzenia promptów
from langchain_google_genai import ChatGoogleGenerativeAI  # Integracja z Google Gemini

# =============================================================================
# KONFIGURACJA ZMIENNYCH ŚRODOWISKOWYCH
# =============================================================================
# Ładowanie zmiennych środowiskowych z pliku .env
# Plik .env powinien zawierać klucze API w formacie:
# TODO_API_KEY=twoj_klucz_tutaj
# GEMINI_API_KEY=twoj_klucz_gemini_tutaj
load_dotenv()

# Pobieranie kluczy API ze zmiennych środowiskowych
# os.getenv() zwraca wartość zmiennej środowiskowej lub None jeśli nie istnieje
TODO_API_KEY = os.getenv("TODO_API_KEY")  # Klucz API dla TODO (jeszcze nie używany)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Klucz API dla Google Gemini

# =============================================================================
# WALIDACJA KLUCZY API
# =============================================================================
# Sprawdzanie czy klucze API zostały poprawnie załadowane
# Jeśli klucz nie istnieje, program zostanie zatrzymany z błędem
if not TODO_API_KEY:
    raise ValueError("Brak zmiennej środowiskowej: TODO_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Brak zmiennej środowiskowej: GEMINI_API_KEY")

# =============================================================================
# KONFIGURACJA MODELU AI
# =============================================================================
# Tworzenie instancji modelu Google Gemini
# - model: "gemini-2.5-flash" - szybki model do podstawowych zadań
# - api_key: klucz autoryzacji do Google AI
# - temperature: 0.3 - kontroluje kreatywność (0.0 = bardzo precyzyjny, 1.0 = bardzo kreatywny)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", api_key=GEMINI_API_KEY, temperature=0.3
)

# =============================================================================
# DEFINICJA PROMPTÓW
# =============================================================================
# Prompt systemowy - definiuje rolę i zachowanie AI
system_prompt = "Jesteś pomocnym asystentem, który może odpowiadać na pytania i pomagać w wykonywaniu zadań."

# Prompt użytkownika - pytanie które zadajemy AI
user_prompt = "Jak się masz?"

# =============================================================================
# TWORZENIE SZABLONU PROMPTU
# =============================================================================
# ChatPromptTemplate łączy różne typy wiadomości w jeden prompt
# Format: [("typ_roli", "treść_wiadomości")]
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),  # Instrukcje dla AI (niewidoczne dla użytkownika)
        ("user", user_prompt),  # Pytanie użytkownika
    ]
)

# =============================================================================
# BUDOWANIE ŁAŃCUCHA AI
# =============================================================================
# Tworzenie łańcucha przetwarzania:
# 1. prompt - formatuje wiadomości
# 2. llm - wysyła do modelu AI i otrzymuje odpowiedź
# 3. StrOutputParser - konwertuje odpowiedź na zwykły tekst
chain = prompt | llm | StrOutputParser()

# =============================================================================
# WYKONANIE I WYŚWIETLENIE WYNIKU
# =============================================================================
# Wywołanie łańcucha z danymi wejściowymi
# invoke() uruchamia cały proces i zwraca wynik
result = chain.invoke({"input": user_prompt})
print(result)
