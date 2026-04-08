from fastapi import FastAPI
from app.routes import ocr


from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Invoice OCR API")

app.include_router(ocr.router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


