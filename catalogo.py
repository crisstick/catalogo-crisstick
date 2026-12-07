import json

texto = '[{"modelo": "Pacman", "precio": 230000, "disponible": true}, {"modelo": "TMNT", "precio": 380000, "disponible": false}, {"modelo": "Street Fighter", "precio": 300000, "disponible": true}]'

total = 0

try:
    datos = json.loads(texto)
    for maquina in datos:
        if maquina.get("disponible"):
            print(f'{maquina["modelo"]} → ${maquina.get("precio", 0)}')
            total += maquina.get("precio", 0)
    print(f"Total disponible: ${total}")
except json.JSONDecodeError as e:
    print("Error al decodificar JSON:", e)