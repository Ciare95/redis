import redis

def main():    
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        r.ping()
        print("Conectado exitosamente a Redis")
        
        print("\n1. Guardando datos del usuario...")
        r.hset("usuario:1", mapping={
            "nombre": "José",
            "edad": "20",
            "ciudad": "Bogotá"
        })
        print("Datos guardados exitosamente")
        
        # 2. Usar HGETALL equivalente para recuperar el usuario completo
        print("\n2. Recuperando datos del usuario...")
        usuario_completo = r.hgetall("usuario:1")
        
        # 3. Imprimir el resultado en la consola
        print("\n3. Resultado:")
        print("=" * 30)
        for campo, valor in usuario_completo.items():
            print(f"{campo}: {valor}")
        print("=" * 30)
        
    except redis.ConnectionError:
        print("Error: No se pudo conectar a Redis")
        print("Asegúrate de que Redis esté ejecutándose en localhost:6379")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
