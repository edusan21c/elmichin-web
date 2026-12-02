from app import create_app
from app.extensions import db
from app.models.cliente import Cliente
from decimal import Decimal

app = create_app()
app.app_context().push()

print('=== FORZANDO VERDAD DE TIENDA 2 EN LA CENTRAL ===')

# 1. Actualizar Colegio Republica
c_cole = Cliente.query.filter(Cliente.nombre.ilike('%COLEGIO REP%')).first()
if c_cole:
    c_cole.saldo_actual = Decimal('618625.00')
    print(f'Colegio actualizado a: {c_cole.saldo_actual}')
else:
    print('No se encontro Colegio')

# 2. Actualizar/Crear Sandra Rios
c_sandra = Cliente.query.filter(Cliente.nombre.ilike('%SANDRA RIOS%')).first()
if not c_sandra:
    c_sandra = Cliente(tienda_id=2, nombre='SANDRA RIOS', saldo_actual=Decimal('3500.00'))
    db.session.add(c_sandra)
    print('Sandra Rios creada con 3500')
else:
    c_sandra.saldo_actual = Decimal('3500.00')
    print('Sandra Rios actualizada a 3500')

# 3. Anular a Nubia Virguez (Ponerla en cero)
c_nubia = Cliente.query.filter(Cliente.nombre.ilike('%NUBIA VIRGUEZ%')).first()
if c_nubia:
    c_nubia.saldo_actual = Decimal('0.00')
    print('Nubia Virguez puesta en cero')

db.session.commit()
print('=== CENTRAL CUADRADA CON LA VERDAD DE TIENDA 2 ===')
