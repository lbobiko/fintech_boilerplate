from fastapi import FastAPI

app = FastAPI(
    title="Asynchroniczny Ekosystem FinTech",
    version="0.1.0",
    description="Boilerplate FastAPI do integracji bazy danych, Stripe Sandbox i Airalo API."
)


@app.get("/")
async def root():
    return {"message": "FinTech boilerplate działa poprawnie"}