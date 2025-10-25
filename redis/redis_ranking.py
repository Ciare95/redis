import redis

def main():
    # Conectar a Redis (configuración por defecto)
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Verificar conexión
        r.ping()
        print("Conectado exitosamente a Redis")
        
        # 1. Usar ZADD equivalente para agregar puntuaciones
        print("\n1. Agregando puntuaciones al ranking...")
        r.zadd("ranking", {
            "Ana": 100,
            "Luis": 200,
            "Carlos": 150
        })
        print("Puntuaciones agregadas exitosamente")
        
        # 2. Usar ZREVRANGE equivalente para mostrar ranking completo con puntuaciones
        print("\n2. Mostrando ranking completo (de mayor a menor puntuacion)...")
        ranking = r.zrevrange("ranking", 0, -1, withscores=True)
        
        # 3. Imprimir el resultado
        print("\n3. Resultado:")
        print("=" * 30)
        for posicion, (nombre, puntuacion) in enumerate(ranking, 1):
            print(f"{posicion}. {nombre}: {int(puntuacion)} puntos")
        print("=" * 30)
        
    except redis.ConnectionError:
        print("Error: No se pudo conectar a Redis")
        print("Asegurate de que Redis este ejecutandose en localhost:6379")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
