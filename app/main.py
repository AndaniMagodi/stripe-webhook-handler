from fastapi import FastAPI

app = FastAPI(title="Stripe Webhook Handler", description="A simple FastAPI application to handle Stripe webhooks.", version="1.0.0" )

@app.get("/")
def root():
    return {"message": "Stripe Webhook Handler"}