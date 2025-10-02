# Para ejecutarlo se usa: uvicorn api:app --reload
import json
from fastapi import FastAPI
import sqlite3

app = FastAPI()

def database():
    try:
        conn = sqlite3.connect("api.db")
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS storage (name TEXT PRIMARY KEY,
                    units TEXT,
                        value TEXT,
                       description TEXT,
                       image TEXT
                         )
                       ''')
        storage = get_storage_json()
        for name,datos in storage.items():
            cursor.execute('''INSERT OR REPLACE INTO storage (name,units,value,description,image)
                           VALUES (?,?,?,?,?)''', (name,datos['units'], datos['value'], datos['description'], datos['image']))
            conn.commit()
    except Exception as e:
      print(f"Error al crear base de datos: {e}")
    finally:
            conn.close()
        
def get_storage_json(archivo=r"C:\Users\HP 8300\Desktop\Python\atoztore\api.json"):
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        raise ValueError(f"Error no se encontro: {archivo}")
    except json.JSONDecodeError:
        raise ValueError("Error: El archivo JSON es invalido")
    
def get_storage():
    try:
        conn = sqlite3.connect(r"C:\Users\HP 8300\Desktop\Python\atoztore\api.db")
        cursor = conn.cursor()
        cursor.execute("SELECT name,units,value,description,image FROM storage")
        filas = cursor.fetchall()
        storage = {}
        for fila in filas:
            name,units,value,description,image = fila
            storage[name] = {
                "units": units,
                "value": value,
                "description": description,
                "image": image
            }
        return storage
    except sqlite3.Error as e:
        raise ValueError(f"Error en la base de datos: {e}")
    finally:
        conn.close()
database()

@app.get("/storage")
def storage_api():
    try:
        storage = get_storage()
        return storage
    except ValueError as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": f"error inesperado: str(e)"}
    
@app.get("/test")
def test_endpoint():
    return {"mensaje": "¡Hola, FastAPI funciona!"}

