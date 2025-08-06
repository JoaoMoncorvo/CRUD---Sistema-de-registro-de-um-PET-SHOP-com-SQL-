from time import sleep
import sqlite3

# Conexão com o banco e criação da tabela
def conectar_banco():
    conexao = sqlite3.connect('meu_banco.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            tipo TEXT NOT NULL,
            endereco TEXT NOT NULL,
            idade REAL NOT NULL,
            peso REAL NOT NULL,
            raca TEXT NOT NULL
        )
    ''')
    conexao.commit()
    return conexao, cursor

def Cadastrar():
    conexao, cursor = conectar_banco()
    while True:
        nome = str(input('me diga o nome e sobrenome do pet: '))
        tipo = str(input('qual tipo do pet? [cachorro/gato]')).lower()
        endereco = str(input('qual endereco o pet mora: ')).lower()
        idade = float(input('qual idade aproximada do pet(em anos): '))
        peso = float(input('qual o peso aproximado do pet? (em kg): '))
        raca = str(input('qual a raca do pet? ')).lower()

        cursor.execute('''
            INSERT INTO pets (nome, tipo, endereco, idade, peso, raca)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (nome, tipo, endereco, idade, peso, raca))
        conexao.commit()

        escolhaFinal = int(input('voce deseja: Regitrar mais um pet[1] ou Voltar ao menu [2]: '))
        if escolhaFinal == 1:
            continue
        elif escolhaFinal == 2:
            break
    conexao.close()

def Menu():
    while True:
        print('1. Cadastrar um novo pet')
        print('2. Alterar os dados do pet cadastrado')
        print('3. Deletar um pet cadastrado ')
        print('4. listar todos os pets cadastrados ')
        print('5. Listar pets por algum criterio (idade, nome, raca)')
        print('6. Sair')
        escolha = int(input('digite sua opcao: '))
        if 1 <= escolha <= 6:
            return escolha
        else:
            print('Opcao invalida! lista de opcoes: 1, 2, 3, 4, 5 e 6')
            sleep(2)
            continue

def AlterarDados():
    conexao, cursor = conectar_banco()
    while True:
        nome_busca = input('me diga o nome do PET que voce quer alterar os dados: ')
        cursor.execute('SELECT * FROM pets WHERE nome = ?', (nome_busca,))
        pets_encontrados = cursor.fetchall()

        if not pets_encontrados:
            print('Nenhum pet com esse nome foi encontrado.')
            continue

        for i, pet in enumerate(pets_encontrados):
            print(f"{i + 1} - {pet}")

        indice = int(input(f'me diga, qual o indice do pet nomeado {nome_busca} voce quer alterar os dados: '))
        if 1 <= indice <= len(pets_encontrados):
            pet_id = pets_encontrados[indice - 1][0]
            campo = input(f'me diga qual dado voce quer alterar do pet {nome_busca}: ').lower()
            novo_valor = input(f'quer substituir o {campo} por qual? ').lower()

            if campo in ['nome', 'tipo', 'endereco', 'raca']:
                cursor.execute(f'UPDATE pets SET {campo} = ? WHERE id = ?', (novo_valor, pet_id))
            elif campo in ['idade', 'peso']:
                cursor.execute(f'UPDATE pets SET {campo} = ? WHERE id = ?', (float(novo_valor), pet_id))
            else:
                print('Campo inválido.')
                continue

            conexao.commit()
            print('troca feita com sucesso.')
        else:
            print('indice inválido')

        perguntaFinal = int(input('Quer alterar mais um dado[1] ou voltar ao menu inicial[2] (digite apenas [1/2])? '))
        if perguntaFinal == 2:
            break
    conexao.close()

def DeletarPet():
    conexao, cursor = conectar_banco()
    while True:
        nome_pet = input('diga o nome do pet completo do pet que voce quer excluir do sistema: ')
        cursor.execute('SELECT * FROM pets WHERE nome = ?', (nome_pet,))
        resultado = cursor.fetchall()

        if not resultado:
            escolha = int(input(f'o pet {nome_pet} nao foi encontrado no sistema, deseja pesquisar outro ou voltar ao menu? [1/2]'))
            if escolha == 1:
                continue
            else:
                print('voltando ao menu inicial...')
                break
        else:
            confirmacao = input(f'tem certeza que deseja excluir o pet {nome_pet} do sistema?[S/N]').upper()
            if confirmacao == 'S':
                cursor.execute('DELETE FROM pets WHERE nome = ?', (nome_pet,))
                conexao.commit()
                print(f'o pet {nome_pet} foi excluido com sucesso.')
                break
            else:
                print('saindo da tela de exclusao, voltando ao menu inicial...')
                break
    conexao.close()

def ListarPets(): 
    conexao, cursor = conectar_banco()
    while True:
        cursor.execute('SELECT nome, tipo, raca FROM pets')
        pets = cursor.fetchall()
        print('SEGUE ABAIXO, A LISTA DE TODOS OS PETS REGISTRADOS:\n')
        for pet in pets:
            print(f'{pet[0]}, {pet[1]} da raca {pet[2]}')
        pergunta = int(input('quer repetir ou voltar a tela inicial?? [1/2]'))
        if pergunta == 2:
            break
    conexao.close()

def ListarPorCriterio(): 
    conexao, cursor = conectar_banco()
    while True:
        criterio = input('me diga o criterio que voce quer filtrar: [nome/endereco/idade/peso/raca/tipo] ').lower()
        valor = input(f'agora me diga, pets com qual {criterio} voce quer listar? [escreva exatamente]: ')

        if criterio in ['idade', 'peso']:
            cursor.execute(f'SELECT * FROM pets WHERE {criterio} = ?', (float(valor),))
        else:
            cursor.execute(f'SELECT * FROM pets WHERE {criterio} = ?', (valor,))
        
        resultado = cursor.fetchall()
        if resultado:
            for pet in resultado:
                print(pet)
        else:
            print('pets nao encontrados, tente novamente.')
            continue

        escolha = int(input('quer filtrar mais alguma coisa[1] ou quer voltar ao Menu principal[2]? [1/2]'))
        if escolha == 2:
            break
    conexao.close()
