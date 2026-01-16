from faker import Faker

#inicializar faker 
fake = Faker("es_MX")

#cantidad de registros a generar
TOTAL_USUARIOS = 50

print("=== LISTA DE USAURIOS FICTICIOS ===\n")

for i in range(1, TOTAL_USUARIOS + 1):
    print (f"usaurio #{i}")
    print (f"Nombre completo; {fake.name()}")
    print(f"Correo electrónico: {fake.email()}")
    print(f"Dirección: {fake.address()}")
    print(f"Nombre de usuario: {fake.user_name()}")
    print("-" * 45)