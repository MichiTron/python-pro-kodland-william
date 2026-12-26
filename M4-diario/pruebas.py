# Pruebas del diario. Uso: python pruebas.py
# Usan una base de datos en memoria, así que no tocan instance/diary.db
import os

os.environ['DATABASE_URL'] = 'sqlite://'

from main import app, db, User, Card  # noqa: E402


def registrar_y_entrar(correo):
    cliente = app.test_client()
    cliente.post('/reg', data={'email': correo, 'password': 'clave-prueba'})
    cliente.post('/', data={'email': correo, 'password': 'clave-prueba'})
    return cliente


def total(modelo):
    with app.app_context():
        return db.session.query(modelo).count()


anonimo = app.test_client()
for ruta in ('/index', '/create', '/card/1'):
    assert anonimo.get(ruta).location == '/', ruta

ana = registrar_y_entrar('ana@example.com')
registrar_y_entrar('Ana@example.com ')
anonimo.post('/reg', data={'email': '  ', 'password': '  '})
assert total(User) == 1, 'no se admiten correos repetidos ni vacíos'
with app.app_context():
    assert User.query.first().password != 'clave-prueba'

mala = anonimo.post('/', data={'email': 'ana@example.com', 'password': 'x'})
assert 'incorrectos' in mala.get_data(as_text=True)

vacia = {'title': '  ', 'subtitle': 'b', 'text': 'c'}
ana.post('/form_create', data=vacia)
anonimo.post('/form_create', data=dict(vacia, title='a'))
assert total(Card) == 0

ana.post('/form_create', data=dict(vacia, title='<script>x</script>'))
pagina = ana.get('/card/1').get_data(as_text=True)
assert '<script>' not in pagina and '&lt;script&gt;' in pagina
assert ana.get('/card/99').status_code == 404
assert ana.get('/card/' + '9' * 25).status_code == 404
assert registrar_y_entrar('luis@example.com').get('/card/1').status_code == 404

print('Todas las pruebas pasaron')
