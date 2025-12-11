inventario = [
    {"id": 101, "modelo": "Notebook i5", "status": "ativo"},
    {"id": 102, "modelo": "Desktop i3", "status": "manutenção"},
    {"id": 103, "modelo": "Notebook i7", "status": "ativo"},
    {"id": 104, "modelo": "Servidor Dell", "status": "ativo"}
]

print("--- Relatório de Inventário ---")
print("✅ Máquinas com Status ATIVO:\n")


for item_equipamento in inventario:


    if item_equipamento["status"] == "ativo":

        print(f"ID: {item_equipamento['id']} | Modelo: **{item_equipamento['modelo']}**")

print("\n--- Fim do Relatório ---")