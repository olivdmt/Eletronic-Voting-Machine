import os
import json  # para imprimir os dicionarios
import pickle
import time

# =================================
# --------- Variaveis Globais -----
# =================================

candidatos = {}
eleitores = {}

voto_final = {}

voto_atual = {
    "UF": None,
    "F": None,
    "E": None,
    "S": None,
    "G": None,
    "P": None
}

# =================================
# ---------- Funções  -------------
# =================================

# Função para limpar tela
def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

# Função que le os arquivos de candidatos
# Cria um dicionário com os valores obtidos
def ler_arquivo_candidatos():
    # Tenta abrir o arquivo "candidatos.txt"
    # e criar um dicionario com os valores
    try:
        nome_arquivo = input('Digite o nome do arquivo de candidatos: ')
        with open(nome_arquivo, 'r', encoding='utf8') as candidato:
        # with open('candidatos.txt', 'r', encoding='utf8') as candidato:
            # Exclui a primeira linha: "nome, numero, partida etc...."
            arq = candidato.readline()
            # Percorre o arquivo "candidatos.txt" e criar um dicionario
            # a partir do arquivo
            for linha in candidato:
                if linha:
                    # Remove os espaços no inicio e fim e divide em listas
                    linha = linha.strip()
                    dados = linha.split(',')
                    # Cria um dicionario candidatos para atualizar o dicionario
                    # principal
                    registro_candidato = {
                        'numero': dados[1].strip(),
                        'nome': dados[0].strip(),
                        'partido': dados[2].strip(),
                        'estado': dados[3].strip(),
                        'cargo': dados[4].strip()
                    }
                # Define a chave com o número do candidato
                chave = dados[1].strip()
                # Envia para o dicionario "candidatos"
                candidatos[chave] = registro_candidato
            # formata o dicionario para o print
            # json_formatado = json.dumps(candidatos, indent=4, ensure_ascii=False)
            # print(json_formatado)
        return candidatos
    # Se não for possivel ele gera um erro
    except Exception as e:
        print(f'Erro: Não foi possível importar o arquivo: {e}')
    return None

# Função que le o arquivo de eleitores
# Cria um dicionario com os valores lidos
def ler_arquivo_eleitores():
    global eleitores
    try:
        nome_arquivo = input('Digite o nome do arquivo de eleitores: ')
        with open(nome_arquivo, 'r', encoding='utf8') as eleitor:
        # with open('eleitores.txt', 'r', encoding='utf8') as eleitor:
            for linha in eleitor:
                if linha:
                # Remove os espaços no inicio e fim e divide em listas
                    linha = linha.strip()
                    dados = linha.split(',')
                    # Cria um dicionario candidatos para atualizar o dicionario
                    # principal
                    registro_eleitores = {
                        'nome': dados[0].strip(),
                        'RG': dados[1].strip(),
                        'titulo de eleitor': dados[2].strip(),
                        'cidade': dados[3].strip(),
                        'estado': dados[4].strip()
                    }
                titulo_eleitor = dados[2].strip()
                eleitores[titulo_eleitor] = (registro_eleitores)
            # print(eleitores)
            # json_formatado = json.dumps(eleitores, indent=4, ensure_ascii=False)
            # print(json_formatado)
            return eleitores
    except Exception as e:
        print(f'Erro: Não foi possível importar o arquivo: {e}')
    return None

# Função para fazer a votação passando parâmetros
def votar_candidato(eleitor):

    votoFederalFinalizado = False
    # Mapeamento para ligar a sigla ao nome
    nomes_cargos = {
        "F": "Deputado Federal",
        "E": "Deputado Estadual",
        "S": "Senador",
        "G": "Governador",
        "P": "Presidente"
    }

    # Validação para o tamanho de caracteres
    digito = {
        "F": 4,
        "E": 5,
        "S": 3,
        "G": 2,
        "P": 2
    }

    # Transforma o dicionario em lista pegando somente as chaves
    chaves = list(voto_atual.keys())
    # Define a chave com o Título de eleitor
    chave = eleitor.strip()

    # Verifica se "F" está na chaves, senão começa do inicio
    if "F" in chaves:
        indice_inicio = chaves.index("F")
    else:
        indice_inicio = 0
    # Loop principal (passa por cada cargo uma vez)
    for cargo in chaves[indice_inicio:]:

        # Pega o nome baseado na sigla (Ex: "F" -> "Deputado Federal)
        nome_exibicao = nomes_cargos.get(cargo, cargo)
        # pega o digito baseado na sigla (Ex: "F" -> 4)
        digito_validacao = digito.get(cargo, cargo)
        while True:
            # Pega qual o voto do deputado estadual
            candidato = input(f'\nInforme o voto para {nome_exibicao}: ').strip().upper()

            # Valida o voto
            nome_candidto_display = ""
            partido_display = ""
            voto_temporario = None # Guarda o voto antes de confirmar

            if candidato in candidatos and len(candidato) == digito_validacao:
                # Pega o nome e o partido do Deputado Federal e armazena numa variável
                dados = candidatos[candidato]
                nome_candidto_display = dados['nome']
                partido_display = dados['partido']
                # Imprimi o candidato
                print(f'Candidato {nome_candidto_display} | {partido_display}')
                # Este é o indicie que será adicionado ao dicionario de dicionários
                voto_temporario = str(candidato)

            # Se o voto for BRANCO ou NULO, armazena
            elif candidato == 'B' or candidato == 'N':
                if candidato == 'B':
                    print("Voto em BRANCO")
                    voto_temporario = 'B'
                elif candidato == 'N':
                    print("Voto NULO")
                    voto_temporario = 'N'
            # Se não foi possível encontrar o candidato, voto armazena como NULO
            else:
                print('Candidato não encontrado! Voto NULO será registrado')
                voto_temporario = 'N'

            confirma = input('Confirma (S ou N)? ').strip().upper()

            if confirma == 'S':
                voto_atual[cargo] = voto_temporario
                print('Voto Confirmado!')
                break
            elif confirma == 'N':
                print('Voto cancelado. Digite novamente.')
            else:
                print('Erro digite "S" ou "N"')

    voto_final[chave] = voto_atual.copy()

    persistencia_dados(voto_final)

def persistencia_dados(dado):
    limpar_tela()

    print('\n>> Gerando arquivos')

    with open('votos.bin', 'wb') as arq:
        pickle.dump(dado, arq)
    print('Arquivo "Votos.bin" criado com sucesso!')

    with open('votos.bin', 'rb') as arquivo:
        votos_finais = pickle.load(arquivo)
    # print(votos_finais)
    # print('-----------------------------')
    # print(voto_final)
    # for chave,valor in votos_finais.items():
    #     print(f'{chave}: {valor}')

# =================================
# ------------ VOTAÇÃO ------------
# =================================

def iniciar_votacao():

    global voto_atual
    limpar_tela()

    # Dicionario vazio para o voto atual
    voto_atual = {
        "UF": None,
        "F": None,
        "E": None,
        "S": None,
        "G": None,
        "P": None
    }

    """ Eleitor encontrado deve ser adiconado a esta lista para que não vote novamente """
    titulos_que_ja_votaram = []

    # pega o estado da urna
    uf_urna = input('Informe a UF (Unidade Federal) da urna: ').upper()

    # Envia a UF para o dicionario "voto_atual"
    voto_atual["UF"] = uf_urna

    # pega o titulo da pessoa que irá votar
    tituloEleitor = input('Informe o seu Título de Eleitor: ').strip()
    # se o titulo estiver no dicionario eleitores
    # ele mostra o nome e estado e continua
    if tituloEleitor in eleitores:
        # Armazena os dados do eleitor em variáveis para consumilás
        dados_eleitor = eleitores[tituloEleitor]
        nome = dados_eleitor['nome']
        estado = dados_eleitor['estado']
        print(f'Nome: {nome}')
        print(f'Estado: {estado}')
        # Adiciona o titulo do eleitor a uma lista para teste de erro.
        titulos_que_ja_votaram.append(tituloEleitor)

    """ Exceto para presidente, eleitores só podem votar em candidatos do seu próprio estado."""
    try:
        if uf_urna == estado :
            votar_candidato(tituloEleitor)
        # Se a busca falha ou a regra de estado não for cumprida, registra como "N"
        else:
            voto_atual['F'] = 'N'
    except Exception:
        print('Digite um estado')

# =================================
# ----------- Fluxo  --------------
# =================================

def menu_principal():
    limpar_tela()

    # Flag para definir se foram carregados
    candidatos_carregados = False
    eleitores_carregados = False

    # Variável para armazenar o resultado da apuração em memória
    dados_da_apuracao = None

    while True:
        print('\n --- SISTEMA DE VOTAÇÃO ---')
        print('1 - Ler arquivo de candidatos')
        print('2 - Ler arquivo de eleitores')
        print('3 - Iniciar votação')
        print('4 - Apurar votos')
        print('5 - Mostrar resultados')
        print('6 - Fechar programa')

        # Tentar ler os arquivos "candidatos" e "eleitores"
        opcao = input('escolha uma opção: ')

        if opcao == '1':
            try:
                ler_arquivo_candidatos()
                candidatos_carregados = True
                print(f'\n>> Arquivo "candidatos.txt" carregado. {len(candidatos)} registros')
            except Exception as e:
                candidatos_carregados = False
                print(f'Não foi possivel carregados o arquivo: {e}')
        elif opcao == '2':
            try:
                ler_arquivo_eleitores()
                eleitores_carregados = True
                print(f'\n>> Arquivo "eleitores.txt" carregado. {len(eleitores)}')
            except Exception as e:
                eleitores_carregados = False
                print(f'Não foi possivel carregados o arquivo: {e}')
        elif opcao in ('3', '4', '5'):
            if candidatos_carregados and eleitores_carregados:
                if opcao == '3':
                    iniciar_votacao()
                elif opcao == '4':
                    dados_da_apuracao = apurar_votos()
                elif opcao == '5':
                    divulgacao(dados_da_apuracao)
            else:
                if not candidatos_carregados:
                    print("- O arquivo de candidatos ainda não foi carregado.")
                if not eleitores_carregados:
                    print("- O arquivo de eleitores ainda não foi carregado.")
        elif opcao == '6':
            print("Saindo do sistema...")
            break


# Função responsável por contabilizar os votos e fazer a apuração
def apurar_votos():
    limpar_tela()
    print('\n Iniciando a apuração...')

    resultado_votos = {} # chave: Numero do candidato, Valor: quantidade de votos
    total_brancos = 0
    total_nulos = 0
    total_nominais = 0

    votos_carregados = {}
    # Tenta fazer a leitura do arquivo "votos.bin" se falhar ele tenta até funcionar
    try:
        with open('votos.bin', 'rb') as arq:
            votos_carregados = pickle.load(arq)
    except EOFError as e:
        print(f'Não foi possivel carregar o arquivo. {e}')
    except FileNotFoundError:
        print(f'ERRO: O arquivo "votos.bin" não foi encontrado')
        return None


    # Contabilização dos votos recebido para cada candidato
    # Pega os valores dentro do dicionario criado em 'votos.bin'
    for dados_eleitor in votos_carregados.values():
        # Percorre as chaves e os valores ex: chave -> UF, valor -> MG
        for candidato, voto in dados_eleitor.items():
            if candidato == "UF": # Igonora a chave UF
                continue

            voto_str = str(voto).upper()

            # Branco
            if voto_str == "B":
                total_brancos += 1
            elif voto_str == 'N':
                total_nulos += 1
            else:
                # Voto Nominal (para um candidato específico)
                total_nominais += 1
                if voto_str in resultado_votos:
                    resultado_votos[voto_str] += 1
                else:
                    resultado_votos[voto_str] = 1

    print('Apuração concluída com sucesso!')

    # Retorna todos os dados necessários para a divulgação
    return {
        "nominais": resultado_votos,
        "total_brancos": total_brancos,
        "total_nulos": total_nulos,
        "total_nominais_qtd": total_nominais
    }


def divulgacao(dados_apuracao):
    limpar_tela()
    if not dados_apuracao:
        print("Atenção: É necessário realizar a apuração (Opção 4) antes de divulgar o boletim")
        return
    print(f'\n>> Gerando Boletim da Urna (boletim.txt)...')

    # Recupera os dados retornados pela apuração
    votos_por_candidatos = dados_apuracao['nominais']
    brancos = dados_apuracao['total_brancos']
    nulos = dados_apuracao['total_nulos']
    total_nominais = dados_apuracao['total_nominais_qtd']

    # Calcula total geral de votos computado (Nominais + Brancos + Nulos)
    total_votos_computados = total_nominais + brancos + nulos

    # Total de eleitores aptos (Tamanho do dicionário de eleitores carregado)
    qtd_eleitores_aptos = len(eleitores) if eleitores else 0

    try:
        with open('boletim.txt', 'w', encoding='utf8') as arquivo:
            #Cabeçalho
            arquivo.write('Apuração dos votos:\n')
            arquivo.write(f'Eleitores Aptos: {qtd_eleitores_aptos}\n')
            arquivo.write(f'Total de Votos Nominais: {total_nominais}\n')
            arquivo.write(f'Brancos: {brancos}\n')
            arquivo.write(f'Nulos: {nulos}\n')
            # Quebra de linha
            arquivo.write('-' * 50 + '\n')

            for numero_cand, qtd_votos in votos_por_candidatos.items():
                # Busca dados do candidato no dicionario global 'Candidatos'
                if numero_cand in candidatos:
                    info = candidatos[numero_cand]
                    nome = info["nome"]
                    cargo = info["cargo"]
                    estado = info["estado"]
                else:
                    # Caso o candidato tenha sido removido do arquivo mas tenha recebido votos
                    nome = "Candidato Desconhecido"
                    cargo = "N/A"
                    estado = "N/A"

                # Calculo da porcentagem (beseada no total de votos computados)
                if total_votos_computados > 0:
                    porcetagem = (qtd_votos /total_votos_computados) * 100
                else:
                    porcetagem = 0.0
                # Formata a linha
                linha = (f'Candidato: {nome} | Cargo: {cargo}'
                        f'|Estado: {estado} | Votos: {qtd_votos} ({porcetagem:.1f}%)\n')

                arquivo.write(linha)

            # Se não houver votos nominais
            if not votos_por_candidatos:
                arquivo.write('Nenhuma voto nominal registrado. \n')

        print('Arquivo "boletim.txt" gerado com sucesso!')

        # Mostra na tela também (opcional, mas útil)
        with open('boletim.txt', 'r', encoding='utf8') as leitor:
            print(leitor.read())

    except Exception as e:
        print(f"Erro ao gravar boletim: {e}")


if __name__ == "__main__":
    menu_principal()