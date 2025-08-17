import json

# Lista de diccionarios con información de los nodos
nodos = [
    {"nombre": "Nodo-01", "país": "Chile", "tipo_dispositivo": "Router"},
    {"nombre": "Nodo-02", "país": "Argentina", "tipo_dispositivo": "Switch"},
    {"nombre": "Nodo-03", "país": "Perú", "tipo_dispositivo": "Servidor"}
]

# Guardar la información en un archivo JSON
with open("nodos.json", "w", encoding="utf-8") as archivo:
    json.dump(nodos, archivo, indent=4, ensure_ascii=False)

print("El archivo 'nodos.json' fue creado correctamente.")