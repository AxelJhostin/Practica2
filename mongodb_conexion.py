import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

load_dotenv()

class ConexionMongoDB:
    def __init__(self):
        self.connection_string = os.getenv('MONGO_URI')
        self.database_name = "bduniversidad"
        self.client = None
        self.db = None

    def conectar(self):
        try:
            if not self.client:
                self.client = MongoClient(self.connection_string)
                self.client.admin.command('ping')
                self.db = self.client[self.database_name]
                print("Conexión exitosa a MongoDB Atlas")
            return self.db
        except ConnectionFailure as e:
            print(f"Error de conexión: {e}")
            return None

    def insertar_estudiante(self, datos):
        db = self.conectar()
        if db is not None:
            resultado = db.estudiantes.insert_one(datos)
            print(f"Estudiante insertado con ID: {resultado.inserted_id}")

    def listar_estudiantes(self):
        db = self.conectar()
        if db is not None:
            estudiantes = db.estudiantes.find()
            print("\nLista de Estudiantes:")
            count = 0
            for est in estudiantes:
                count += 1
                print(f"{count}. {est.get('nombre')} | {est.get('carrera')} | {est.get('email')}")
            if count == 0:
                print("   (No hay estudiantes registrados)")

    def buscar_por_carrera(self, carrera):
        db = self.conectar()
        if db is not None:
            query = {"carrera": {"$regex": carrera, "$options": "i"}}
            estudiantes = db.estudiantes.find(query)
            
            print(f"\nBuscando estudiantes de '{carrera}':")
            encontrados = False
            for est in estudiantes:
                encontrados = True
                print(f"- {est.get('nombre')} ({est.get('edad')} años)")
            
            if not encontrados:
                print("   No se encontraron estudiantes en esta carrera.")

def main():
    mongo_db = ConexionMongoDB()
    
    while True:
        print("\nSISTEMA DE GESTIÓN ESCOLAR")
        print("1. Insertar estudiante")
        print("2. Listar todos los estudiantes")
        print("3. Buscar por carrera")
        print("4. Salir")
        
        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            print("\n--- Nuevo Estudiante ---")
            nombre = input("Nombre: ")
            email = input("Email: ")
            try:
                edad = int(input("Edad: "))
            except ValueError:
                print("Error: La edad debe ser un número.")
                continue
            carrera = input("Carrera: ")
            
            estudiante = {
                "nombre": nombre,
                "email": email,
                "edad": edad,
                "carrera": carrera,
                "materias": [],
                "activo": True
            }
            mongo_db.insertar_estudiante(estudiante)

        elif opcion == "2":
            mongo_db.listar_estudiantes()

        elif opcion == "3":
            carrera = input("Escribe la carrera a buscar: ")
            mongo_db.buscar_por_carrera(carrera)

        elif opcion == "4":
            print("Hasta luego")
            break
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()