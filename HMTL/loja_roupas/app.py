from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    """Abre a conexão com o banco de dados SQlite local."""
    conn = sqlite3.connect('loja_roupas.db')
    return conn

def init_db():
    """Cria a tabela 'roupas' automaticamente no banco de dados se ela ainda não existir."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS roupas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            marca TEXT NOT NULL,
            tamanho TEXT NOT NULL
        );
    ''')
    conn.commit()
    conn.close()

# Executa a inicialização da tabela ao rodar o aplicativo
init_db()

@app.route('/')
def index():
    """Rota principal: Busca todas as roupas cadastradas e exibe no HTML"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Consulta SQL para buscar todos os registros
    cursor.execute('SELECT id, marca, tamanho FROM roupas ORDER BY id ASC;')
    roupas_cadastradas = cursor.fetchall()

    conn.close()

    return render_template('cadastro.html', roupas=roupas_cadastradas)

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    """Rota de cadastro: Recebe os dados digitados na tela e insere no banco de dados"""
    marca_digitada = request.form['marca']
    tamanho_digitado = request.form['tamanho']

    conn = get_db_connection()
    cursor = conn.cursor()

    # Comando SQL para inserir novo registro
    cursor.execute(
        'INSERT INTO roupas (marca, tamanho) VALUES (?, ?);',
        (marca_digitada, tamanho_digitado)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)