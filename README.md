#  Projekt: Asynchroniczny Ekosystem FinTech (FastAPI)
## Autor: Łukasz Bobiński nr.ideksu 159651 grupa TECH1
## Cel projektu

Celem projektu było przygotowanie szkieletu aplikacji (boilerplate) w technologii **FastAPI**, umożliwiającej:

- asynchroniczną komunikację z bazą danych,
- integrację z zewnętrznymi usługami (Stripe, Airalo),
- wykorzystanie wzorca Dependency Injection,
- zapewnienie bezpiecznej konfiguracji poprzez zmienne środowiskowe.

---

## Wykorzystane technologie

- **FastAPI** – framework do budowy API
- **SQLAlchemy (Async)** – obsługa bazy danych
- **SQLite (aiosqlite)** – baza danych
- **Pydantic** – walidacja danych
- **httpx** – asynchroniczne zapytania HTTP
- **Uvicorn** – serwer ASGI

---

## Jak uruchomić projekt

### 1. Klonowanie repozytorium

```bash
git clone https://github.com/<twoj_login>/fintech_boilerplate.git
cd fintech_boilerplate
```

### 2. Utworzenie środowiska virtualnego

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalacja zależności

```bash
pip install -r requirements.txt
```

### 4. Konfiguracja `.env`

Utwórz plik `.env` w katalogu głównym projektu:

```env
DATABASE_URL=sqlite+aiosqlite:///./fintech.db
STRIPE_SECRET_KEY_SANDBOX=test_key
AIRALO_API_KEY=test_key
AIRALO_API_SECRET=test_secret
```

### 5. Uruchomienie aplikacji

```bash
uvicorn app.main:app --reload
```

Aplikacja będzie dostępna pod:

http://127.0.0.1:8000

### 6. Dokumentacja API (Swagger)

http://127.0.0.1:8000/docs

---

## Struktura projektu

- `main.py` – główna aplikacja FastAPI
- `config.py` – konfiguracja (zmienne środowiskowe)
- `database.py` – konfiguracja bazy danych
- `models.py` – modele ORM
- `schemas.py` – schematy Pydantic
- `dependencies.py` – dependency injection
- `clients/` – klienci API (Stripe, Airalo)

---

## Konfiguracja i bezpieczeństwo

Dane konfiguracyjne są przechowywane w pliku `.env`, co zapewnia:

- brak hardcodowania kluczy API,
- możliwość łatwej zmiany środowiska,
- zgodność z zasadą Twelve-Factor App.

---

## Baza danych

Zastosowano asynchroniczną konfigurację SQLAlchemy:

- `create_async_engine`
- `async_sessionmaker`

### Modele:

#### User
- id
- email
- stripe_customer_id

#### Transaction
- id
- user_id
- amount
- status (pending / success / failed)

Relacja:
- jeden użytkownik → wiele transakcji

---

## Dependency Injection

Zastosowano mechanizm `Depends()` FastAPI do:

- wstrzykiwania sesji bazy danych (`get_db`)
- wstrzykiwania klientów API (Stripe, Airalo)

---

## Endpointy API

### Podstawowe:
- `GET /` – test działania aplikacji

### Użytkownicy:
- `POST /users` – tworzenie użytkownika
- `GET /users` – lista użytkowników

### Transakcje:
- `POST /transactions` – tworzenie transakcji
- `GET /transactions` – lista transakcji

### Integracje:
- `POST /payments/create-intent` – Stripe PaymentIntent
- `GET /airalo/packages` – lista pakietów eSIM

### Monitoring:
- `GET /health` – sprawdzenie stanu aplikacji

---

## Walidacja danych

Zastosowano Pydantic:

- walidacja email (`EmailStr`)
- walidacja kwoty (`amount > 0`)
- enum statusu transakcji

---

## Swagger / OpenAPI

FastAPI automatycznie generuje dokumentację API:

/docs

Umożliwia:
- testowanie endpointów
- podgląd schematów
- interakcję z API

---

## Integracja z API zewnętrznym

### Stripe

Zaimplementowano asynchronicznego klienta API (`httpx`).

- tworzenie PaymentIntent
- komunikacja REST

Przy użyciu przykłowego klucza API zwracany jest błąd autoryzacji, co potwierdza poprawne zestawienie komunikacji.

---

### Airalo

Zaimplementowano klienta API pobierającego listę pakietów eSIM.

---

## Healthcheck

Endpoint `/health` sprawdza:

- połączenie z bazą danych
- dostępność API Stripe (symulacja)

---

## Asynchroniczność

Aplikacja działa w trybie async:

- baza danych
- API zewnętrzne
- endpointy

---

## Podsumowanie

Projekt spełnia wszystkie wymagania:

- ✔ konfiguracja `.env`
- ✔ async DB
- ✔ ORM
- ✔ Dependency Injection
- ✔ integracje API
- ✔ Swagger
- ✔ healthcheck

Projekt stanowi solidną bazę pod aplikację typu FinTech.
