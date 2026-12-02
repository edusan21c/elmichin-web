from app import create_app
from app.extensions import db
from app.models.factura import Factura
from app.models.cliente import Cliente
from decimal import Decimal

app = create_app()
app.app_context().push()

print('=== BUSCANDO FACTURA FALTANTE EN CENTRAL ===')
f = Factura.query.filter_by(numero_factura='FAC-T1-3392').first()
if f:
    print(f'La factura FAC-T1-3392 SI EXISTE en la Central. Saldo: {f.saldo_pendiente}')
else:
    print('La factura FAC-T1-3392 NO EXISTE en la Central.')

print('=== CLIENTES COLEGIO EN CENTRAL ===')
colegios = Cliente.query.filter(Cliente.nombre.ilike('%COLEGIO%')).all()
for c in colegios:
    suma = sum((fact.saldo_pendiente for fact in c.facturas), Decimal('0.00'))
    print(f'ID: {c.id} | Nombre: {c.nombre} | Saldo: {c.saldo_actual} | Suma Facturas: {suma}')
