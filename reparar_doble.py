from app import create_app
from app.extensions import db
from app.models.cliente import Cliente
from decimal import Decimal

app = create_app()
app.app_context().push()

michin = Cliente.query.filter(Cliente.nombre.ilike('%MICHIN II%')).first()
if michin:
    michin.saldo_actual = Decimal('4211500.00')
    db.session.commit()
    print(f'MICHIN II corregido a: {michin.saldo_actual}')
else:
    print('No se encontro a MICHIN II')
