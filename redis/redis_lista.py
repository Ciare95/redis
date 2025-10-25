import redis

def main():
    # Conectar a Redis (configuración por defecto)
    try:
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # Verificar conexión
        r.ping()
        print("Conectado exitosamente a Redis")
        
        # 1. Usar SADD equivalente para agregar amigos
        print("\n1. Agregando amigos al conjunto...")
        r.sadd("amigos", "Ana", "Luis", "Ana", "Hernan")
        print("Amigos agregados exitosamente")
        
        # 2. Usar SMEMBERS equivalente para mostrar todos los miembros
        print("\n2. Mostrando todos los miembros del conjunto...")
        miembros = r.smembers("amigos")
        
        # 3. Imprimir el resultado
        print("\n3. Resultado:")
        print("=" * 30)
        for miembro in miembros:
            print(miembro)
        print("=" * 30)
        print("Observacion: El duplicado 'Ana' no aparece porque los conjuntos solo almacenan valores unicos")
        
        # 4. Usar SISMEMBER equivalente para verificar si "Luis" existe
        print("\n4. Verificando si 'Luis' existe en el conjunto...")
        existe_luis = r.sismember("amigos", "Hernan")
        print(f"Carlos existe en el conjunto: {existe_luis}")
        
    except redis.ConnectionError:
        print("Error: No se pudo conectar a Redis")
        print("Asegurate de que Redis este ejecutandose en localhost:6379")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
