import redis

def main():
    # Conectar a Redis (configuración por defecto)
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Verificar conexión
        r.ping()
        print("Conectado exitosamente a Redis")
        
        # 1. Usar LPUSH equivalente para agregar tareas
        print("\n1. Agregando tareas a la lista...")
        r.lpush("tareas", "estudiar", "comer", "dormir")
        print("Tareas agregadas exitosamente")
        
        # 2. Usar LRANGE equivalente para obtener la lista completa
        print("\n2. Recuperando lista completa de tareas...")
        lista_tareas = r.lrange("tareas", 0, -1)
        
        # 3. Imprimir el resultado
        print("\n3. Resultado:")
        print("=" * 30)
        for i, tarea in enumerate(lista_tareas):
            print(f"{i}: {tarea}")
        print("=" * 30)
        
    except redis.ConnectionError:
        print("Error: No se pudo conectar a Redis")
        print("Asegurate de que Redis este ejecutandose en localhost:6379")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
