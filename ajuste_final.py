from app import create_app
from app.extensions import db
from app.models.cliente import Cliente
from decimal import Decimal

app = create_app()
app.app_context().push()

print('=== AJUSTE FINAL DE SALDOS EN CENTRAL ===')
clientes = Cliente.query.all()
arreglados = 0

for c in clientes:
    deuda_real = sum((f.saldo_pendiente for f in c.facturas), Decimal('0.00'))
    if c.saldo_actual != deuda_real:
        c.saldo_actual = deuda_real
        arreglados += 1

db.session.commit()
print(f'Clientes corregidos: {arreglados}')
