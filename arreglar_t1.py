from app import create_app
from app.extensions import db
from app.models.cliente import Cliente
from decimal import Decimal

app = create_app()
app.app_context().push()

print('=== RECALCULANDO SALDOS EN TIENDA 1 ===')
clientes = Cliente.query.all()
arreglados = 0

for c in clientes:
    deuda_real = sum((f.saldo_pendiente for f in c.facturas), Decimal('0.00'))
    if c.saldo_actual != deuda_real:
        print(f'Corrigiendo {c.nombre}: Antes {c.saldo_actual} -> Ahora {deuda_real}')
        c.saldo_actual = deuda_real
        arreglados += 1

db.session.commit()
print(f'=== REPARACION COMPLETA: {arreglados} clientes corregidos ===')
