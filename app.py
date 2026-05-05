from flask import Flask, render_template

app = Flask(_name_)

@app.route('/index')
@app.route('/')
def index():
    return render_template ('index.html')

@app.route('/Contato')
def contato():
    nome = "Lucas"
    return 'pagina de Contato'

if _name_ == '_main_':
    app.run()