from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def halaman_utama():
    return {"pesan":"Halo ini proyek fast api saya"}

@app.get("/sapa/{nama}")
def sapa_pengguna(nama:str):
    return {"pesan":f"Halo, {nama}!"}
