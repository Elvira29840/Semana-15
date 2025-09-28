# informacion_personal.py
# Tarea: Trabajando con Diccionarios en Python

# 1. Crear un diccionario con claves mínimas
informacion_personal = {
    "nombre": "Elvira Angulo",      # nombre ficticio
    "edad": 38,                   # edad (luego la eliminaremos)
    "ciudad": "Quevedo",            # ciudad inicial
    "profesion": "Estudiante"     # profesión inicial (se actualizará)
}

# 2. Acceder al valor asociado con la clave "ciudad" y mostrarlo
ciudad_actual = informacion_personal["ciudad"]
print("Ciudad actual:", ciudad_actual)

# 3. Modificar la ciudad (cambiar a otra)
informacion_personal["ciudad"] = "Los Rios"
print("Ciudad modificada a:", informacion_personal["ciudad"])

# 4. Agregar o actualizar la clave "profesion"
# Si quieres solo agregar si NO existe, usa `if "profesion" not in ...` o `.setdefault`
# Aquí la actualizamos (funciona si existe o no)
informacion_personal["profesion"] = "Ingeniera de Sistemas"
print("Profesión asignada/actualizada:", informacion_personal["profesion"])

# 5. Verificar si la clave "telefono" existe; si no, agregarla
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "0985189822"  # número ficticio
    print("Se agregó la clave 'telefono'.")
else:
    print("'telefono' ya existe:", informacion_personal["telefono"])

# 6. Eliminar la clave "edad" porque no es necesaria
# .pop devuelve el valor eliminado (o None si no existe)
edad_eliminada = informacion_personal.pop("edad", None)
print("Edad eliminada:", edad_eliminada)

# 7. Imprimir el diccionario final
print("\nDiccionario final:")
print(informacion_personal)
