import requests


try:
    respuesta = requests.get("https://mindicador.cl/api", timeout=0.1)
    datos = respuesta.json()
    dolar = datos["dolar"]["valor"]
    uf = datos["uf"]["valor"]

    precio_usd = 230000 / dolar
    print("Dólar:", dolar)
    print("UF:", uf)
    print("Precio en USD:", f"{precio_usd:.2f}")
except requests.RequestException as e:
    print("Error al obtener los datos:", e)


