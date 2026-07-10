from core.actividades import ActividadesService

s = ActividadesService()

print("CLIENTES")
print(s.clientes)

print()

print("JEP")
print(s.obtener_cliente("JURISDICCIÓN ESPECIAL PARA LA PAZ (JEP CONTI)"))