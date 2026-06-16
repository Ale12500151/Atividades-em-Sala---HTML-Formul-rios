from flask import Flask, jsonify, request, render_template, redirect
import dados

app = Flask(__name__)

biblioteca = dados.carregar_do_arquivo()

# principal
@app.route('/')
def inicio():
    return render_template(
        'biblioteca.html',
        biblioteca=biblioteca
    )

# api rest
@app.route('/biblioteca', methods=['get', 'post'])
@app.route('/biblioteca/<isbn>', methods=['get', 'put', 'delete'])
def gerenciar_livros(isbn=None):

    # listar todos
    if request.method == 'get' and isbn is None:
        return jsonify(biblioteca)

    # buscar por isbn
    if request.method == 'get' and isbn is not None:
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                return jsonify(livro)

    # criar livro
    if request.method == 'post':
        novo_livro = request.get_json()

        biblioteca.append(novo_livro)

        dados.salvar_no_arquivo(biblioteca)

        return jsonify("livro criado com sucesso"), 201

    # atualizar livro
    if request.method == 'put':

        novos_dados = request.get_json()

        for livro in biblioteca:

            if livro['isbn'] == isbn:

                for chave, valor in novos_dados.items():
                    livro[chave] = valor

                dados.salvar_no_arquivo(biblioteca)

                return jsonify("livro alterado com sucesso"), 200

    #deletar livro
    if request.method == 'delete':

        for livro in biblioteca:

            if livro['isbn'] == isbn:

                biblioteca.remove(livro)

                dados.salvar_no_arquivo(biblioteca)

                return jsonify("livro deletado com sucesso"), 200


#  formulario para adicionar livro
@app.route('/adicionar', methods=['POST'])
def adicionar():

    novo_livro = {
        "isbn": request.form['isbn'],
        "titulo": request.form['titulo'],
        "autor": request.form['autor']
    }

    biblioteca.append(novo_livro)

    dados.salvar_no_arquivo(biblioteca)

    return redirect('/')


#  formulario para atualizar 
@app.route('/atualizar', methods=['POST'])
def atualizar():

    isbn = request.form['isbn']

    for livro in biblioteca:

        if livro['isbn'] == isbn:

            livro['titulo'] = request.form['titulo']
            livro['autor'] = request.form['autor']

            break

    dados.salvar_no_arquivo(biblioteca)

    return redirect('/')


# formulario para deletar 
@app.route('/deletar/<isbn>', methods=['POST'])
def deletar(isbn):

    for livro in biblioteca:

        if livro['isbn'] == isbn:

            biblioteca.remove(livro)

            break

    dados.salvar_no_arquivo(biblioteca)

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)