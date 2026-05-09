# python -m venv venv
# venv/scripts/activate
# pip install flask
# pip install python-dotenv
from flask import *
from dotenv import load_dotenv
import os

from supabase import create_client

load_dotenv()
supabase_url = os.getenv('SUPABASE_URL')
supabase_key = os.getenv('SUPABASE_KEY')
supabase = create_client(supabase_url,supabase_key)

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')
        print(email,senha)

        resposta = supabase.table('usuarios').select('*').eq('email',email).eq('senha',senha).execute()
        
        if len(resposta.data) > 0:
            print('Login confirmado')
            return redirect(url_for('tarefas'))
        else:
            print('Usuário não cadastrado')

    return render_template('index.html')

@app.route('/tarefas')
def tarefas():
    return render_template('tarefas.html')

@app.route('/cadastro')
def cadastro():
    return render_template('cadastro.html')

if __name__ == '__main__':
    app.run(debug=True)
