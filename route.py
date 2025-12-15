from bottle import Bottle, route, run, request, response, static_file, template
from classes import BancoDados
import os

app = Bottle()
banco = BancoDados()

# Servir arquivos estáticos
@app.route('/static/<filename:path>')
def serve_static(filename):
    return static_file(filename, root='./app/static')

# Página de login
@app.route('/')
def login():
    return '''
    <html>
    <head><title>Login</title>
    <style>
        body { font-family: Arial; text-align: center; margin-top: 100px; }
        input { padding: 10px; margin: 5px; }
        button { padding: 10px 20px; }
    </style>
    </head>
    <body>
        <h1>🔐 Login Estante Virtual</h1>
        <form method="POST" action="/login">
            <input type="text" name="usuario" placeholder="Usuário" required><br>
            <input type="password" name="senha" placeholder="Senha" required><br>
            <button>Entrar</button>
        </form>
        <p><b>Usuário:</b> admin <b>Senha:</b> 1234</p>
    </body>
    </html>
    '''

@app.route('/login', method='POST')
def fazer_login():
    usuario = request.forms.get('usuario')
    senha = request.forms.get('senha')
    
    if banco.fazer_login(usuario, senha):
        response.set_cookie("usuario", usuario)
        return f'''
        <script>
            alert("Login realizado! Bem-vindo, {usuario}");
            window.location.href = "/pagina";
        </script>
        '''
    else:
        return "Login falhou! <a href='/'>Tentar novamente</a>"

# Página principal
@app.route('/pagina')
def pagina():
    usuario = request.get_cookie("usuario")
    if not usuario:
        return "Faça login primeiro! <a href='/'>Login</a>"
    
    return template('app/views/html/pagina.tpl', 
                   usuario=usuario, 
                   itens=banco.itens, 
                   total=len(banco.itens))

# Adicionar item
@app.route('/adicionar', method='POST')
def adicionar():
    usuario = request.get_cookie("usuario")
    if not usuario:
        return "Faça login primeiro! <a href='/'>Login</a>"
    
    tipo = request.forms.get('tipo')
    titulo = request.forms.get('titulo')
    ano = request.forms.get('ano')
    extra = request.forms.get('extra')
    
    banco.adicionar_item(tipo, titulo, ano, extra)
    return '<script>window.location.href = "/pagina";</script>'

# Remover item
@app.route('/remover/<id:int>')
def remover(id):
    usuario = request.get_cookie("usuario")
    if not usuario:
        return "Faça login primeiro! <a href='/'>Login</a>"
    
    banco.remover_item(id)
    return '<script>window.location.href = "/pagina";</script>'

# Logout
@app.route('/logout')
def logout():
    response.delete_cookie("usuario")
    return '<script>window.location.href = "/";</script>'

if __name__ == '__main__':
    # Criar estrutura de pastas se não existir
    os.makedirs("app/static/css", exist_ok=True)
    os.makedirs("app/static/js", exist_ok=True)
    os.makedirs("app/views/html", exist_ok=True)
    os.makedirs("app/views/dados", exist_ok=True)
    
    run(app, host='0.0.0.0', port=8080, debug=True)