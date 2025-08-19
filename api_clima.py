from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/clima/{ciudad}",
         description="Obtiene el clima actual de una ciudad",
         response_description="Diccionario con ciudad y clima")
def get_clima(ciudad: str):
    url = f"https://wttr.in/{ciudad}?format=%C+%t"
    respuesta = requests.get(url)
    return {"ciudad": ciudad, "clima": respuesta.text}