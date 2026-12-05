
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.chat import router as chat_router

app = FastAPI(
    title="SaralNepali API",
    description="Nepali Government Document Assistant",
    version="1.0.0"
)
app.include_router(chat_router)

# CORS configuration for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to SaralNepali API",
        "status": "running"
    }
print("\nREGISTERED ROUTES:")

for path, details in app.openapi()["paths"].items():
    print(path, list(details.keys()))