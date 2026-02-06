import json
import os
import sys
import time

def menu_escolha():
    try:
        menu_retorno = int(input('Digite sua escolha (1/2): '))
        if menu_retorno == 1:
            return True
        elif menu_retorno == 2:
            return False    
    except:
        return None
#Decisao de fechar/ficar o/no programa


def primeiro_menu():
    try:
        decisao_principal = int(input('Decisão: '))
    except:
        decisao_principal = None
    return decisao_principal


def menu_principal(acessar_menu):
    while True:
        if acessar_menu == True:
            print('-'*20)
            print('1 - Criar conta\n2 - Acessar a conta\n3 - Sair')
            decisao_primeiro_principal = primeiro_menu()
            if decisao_primeiro_principal == 1:
                validar_json()
                criar_conta()
        
            if decisao_primeiro_principal == 2:
                nome = validar_nome_user(input('Digite seu nome de Login: '))
                try:
                    senha = int(input('Digite sua senha: '))
                except:
                    print('Digite somente numeros')
                login = acessar_conta(nome,senha)
                if login == None:
                    print('falha ao acessar a conta, confirme seus dados e tente noavamente ')
                    menu_principal(True)
                elif login == False:
                    print('Senha ou Login incorreto/invalido')
                    time.sleep(1)
                    menu_principal(True)
                else:
                    menu_cliente(nome)

            elif decisao_primeiro_principal == 3:
                fechar_programa()
            else:
                print('opçao invalida')
                time.sleep(1)
                continue



def fechar_programa():
    print('Fechando programa')
    print('.')
    print('.')
    print('.')
    sys.exit()


def eh_numero(numero):
    try:
        int(numero)
        return True
    except ValueError:
        return False


def validar_json():
    ARQUIVO = "clientes.json"
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "w", encoding="utf-8") as arq:
            json.dump([], arq)
        return []

    with open(ARQUIVO, "r", encoding="utf-8") as arq:
        return json.load(arq)
    

def cliente_existente(nome):
    try:
        with open('clientes.json', 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)
        for cliente in clientes:
            if cliente['nome'] == nome:
                return True
        return False
            ##tenho q pegar o arquivo json, transformar em dicionario e ent
            # fazer a comparaçao iterando os nomes
    except FileNotFoundError:
        return False

    
def criar_conta():
    nome = input("Digite seu nome de usuario:")
    if cliente_existente(nome) == False:
        while True:
            try:
                senha = int(input('Digite sua senha (somente numeros)): '))
                break
            except:
                print("Digite apenas numeros")
        #Caso digitar letras
        dados_criacao_conta = {
            'nome': nome,
            'senha': senha,
            'saldo': 10
        }
  
        with open('clientes.json', 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            dados.append(dados_criacao_conta)
        with open('clientes.json', 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=3, ensure_ascii=False)
        print('\n'*10)
        print('Login criado com succeso...')
        menu_principal(True)
    else:
        print('Nome de login existente\n')
        criar_conta()


def validar_nome_user(nome):
    with open('clientes.json', 'r', encoding='utf-8') as arquivo:
        clientes = json.load(arquivo)
        for cliente in clientes:
            if cliente['nome'] == nome:
                return nome
        return False


def validar_senha(nome, senha):
    with open('clientes.json', 'r', encoding='utf-8') as arquivo:
        clientes = json.load(arquivo)
    for cliente in clientes:
        if cliente['nome'] == nome and cliente['senha'] == senha:
            return True
    else:
        return False
    

def acessar_conta(nome,senha):
    if nome == False:
        return False
    else:
        try:
            senha_correta = validar_senha(nome,senha)
            if senha_correta == True:
                return True
                # return nome
            elif senha_correta == False:
                print('senha errada')
        except:
            print('Senha incorreta')
            acessar_conta()


def indice_cliente(nome):
    with open('clientes.json', 'r', encoding='utf-8') as arquivo:
        clientes = json.load(arquivo)
    for indice in range(len(clientes)):
        if clientes[indice]['nome'] == nome:
            return indice


def transferencia(indice_logado, indice_recebente, valor_transferencia):
    try:
        with open('clientes.json', 'r', encoding='utf-8') as arquivo_leitura:
            clientes = json.load(arquivo_leitura)
        clientes[indice_logado]['saldo'] = (clientes[indice_logado]['saldo'] - valor_transferencia)
        clientes[indice_recebente]['saldo'] = (clientes[indice_recebente]['saldo'] + valor_transferencia)

        with open('clientes.json', 'w', encoding='utf-8') as arquivo_escrita:
            json.dump(clientes,arquivo_escrita, indent=3, ensure_ascii=False )
        
        return True
    except:
        return False


def menu_cliente(nome):
    indice_logado = indice_cliente(nome)
    while True:
        with open('clientes.json', 'r', encoding='utf-8') as arquivo:
            clientes = json.load(arquivo)
        print('\n'*10)
        print(f'ola {nome}')
        print('-'*20)
        print(f'Saldo:{clientes[indice_cliente(nome)]['saldo']}')
        print('-'*20)
        print('1 - Transferir para outro usuario\n2 - Sair')
        try:
            decisao_cliente = int(input())
        except ValueError:
            print('Digite apenas número...')
            time.sleep(2)
            continue

        if decisao_cliente == 1:
            nome_recebente = validar_nome_user(input('Digite o nome de login do recebente: '))
            if nome_recebente == False:
                print('Nome Invalido') 
                time.sleep(2)
                continue

            elif nome == nome_recebente:
                print("Digite um usuario que nao seja vc...")
                time.sleep(2)
                continue

            elif nome_recebente is not None:
                try:
                    valor_transferencia = int(input('Digite o valor da transferência: '))
                except ValueError:
                    print('Transferência inválida, tente novamente')
                    time.sleep(2)
                    continue

            if clientes[indice_logado]['saldo'] <= 0:
                print('Seu saldo esta zerado')
                time.sleep(2)
                continue

            elif clientes[indice_logado]['saldo'] < valor_transferencia:
                print('Valor de transferencia maior que o saldo disponivel')
                time.sleep(2)
            elif clientes[indice_logado]['saldo'] >= valor_transferencia:
                indice_recebente = indice_cliente(nome_recebente)
                transaçao_validaçao = transferencia(indice_logado,indice_recebente,valor_transferencia)
                print(transaçao_validaçao)
            else:
                print('Nao foi possivel realizar a transferencia, tente de novo')

        elif decisao_cliente == 2:
            sys.exit()

        else:
            print('Opção inválida...')

def deletar_conta():
    print('s')
    
print('ola, bem vindo ao Bank KK')
print('-'*20 + '\n1 - Acessar menu\n2 -Sair')
print('-'*20)

acessar_menu = menu_escolha()
menu_principal(acessar_menu)
