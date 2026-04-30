from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx
from typing import Optional, List

app = FastAPI(title="Dog API", description="API para buscar perros por raza")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DOG_API_URL = "https://api.thedogapi.com/v1"

@app.get("/")
def root():
    return {"message": "Bienvenido a Dog API", "docs": "/docs"}

@app.get("/breeds/")
async def get_all_breeds():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{DOG_API_URL}/breeds")
        if response.status_code == 200:
            return response.json()
        raise HTTPException(status_code=response.status_code, error="Error fetching breeds")

@app.get("/search/")
async def search_breeds(q: Optional[str] = None):
    async with httpx.AsyncClient() as client:
        if q:
            response = await client.get(f"{DOG_API_URL}/breeds/search?q={q}")
        else:
            response = await client.get(f"{DOG_API_URL}/breeds")
        
        if response.status_code == 200:
            return response.json()
        raise HTTPException(status_code=response.status_code, error="Error searching breeds")

@app.get("/breeds/{breed_id}")
async def get_breed_by_id(breed_id: int):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{DOG_API_URL}/breeds/{breed_id}")
        if response.status_code == 200:
            return response.json()
        raise HTTPException(status_code=404, detail="Breed not found")

@app.get("/images/{image_id}")
async def get_image(image_id: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{DOG_API_URL}/images/{image_id}")
        if response.status_code == 200:
            return response.json()
        raise HTTPException(status_code=404, detail="Image not found")