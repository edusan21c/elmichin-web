from app import create_app
from app.extensions import db
from app.models.cliente import Cliente
from decimal import Decimal

app = create_app()
app.app_context().push()

print('=== RECALCULANDO SALDOS EN LA CENTRAL ===')
clientes = Cliente.query.all()
arreglados = 0

for c in clientes:
    # Sumamos el saldo pendiente real de sus facturas en la Central
    deuda_real = sum((f.saldo_pendiente for f in c.facturas), Decimal('0.00'))
    
    # Si el saldo del cliente no coincide, lo actualizamos
    if c.saldo_actual != deuda_real:
        print(f'Corrigiendo {c.nombre}: Antes {c.saldo_actual} -> Ahora {deuda_real}')
        c.saldo_actual = deuda_real
        arreglados += 1

db.session.commit()
print(f'=== REPARACION COMPLETA: {arreglados} clientes corregidos en la Central ===')
