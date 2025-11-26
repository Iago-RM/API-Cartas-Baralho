
import requests
import sqlite3



#Cria ou conecta no banco de dados
conexao = sqlite3.connect("projeto_rpa.db")

#Cria um cursor para aplicar comandos para o banco
cursor = conexao.cursor()


#Cria a tabela se ela não existir
cursor.execute("""
CREATE TABLE IF NOT EXISTS cartas(
               numero TEXT NOT NULL,
               naipe TEXT NOT NULL,
               imagem TEXT NOT NULL,
               PRIMARY KEY(numero, naipe)
               )
""")

#Função para enviar a carta para o banco
def enviar_carta(carta):
    
    try:
        #Envia o valor, naipe, e link da imagem da carta para o banco de dados
        cursor.execute("INSERT INTO cartas (numero, naipe, imagem) VALUES (?, ?, ?)", (carta[0], carta[1], carta[2]))
        
    except:
        #Informa se a carta ja existir no banco
        print(f"A carta {carta[0]} de {carta[1]} ja esta no banco de dados")
    conexao.commit()
def mostrar_cartas():
    cursor.execute("SELECT * FROM cartas")
    cartas = cursor.fetchall()

    for carta in cartas:
        print(carta)



#Traduz os numeros e naipes da carta
def traduzir(numero, naipe):
    novo_num = ""
    novo_naipe = ""
    match numero:
        case "ACE":
            novo_num = "AS"
        case "2":
            novo_num = "Dois"
        case "3":
            novo_num = "Tres"
        case "4":
            novo_num = "Quatro"
        case "5":
            novo_num = "Cinco"
        case "6":
            novo_num = "Seis"
        case "7":
            novo_num = "Sete"
        case "8":
            novo_num = "Oito"
        case "9":
            novo_num = "Nove"
        case "10":
            novo_num = "Dez"
        case "JACK":
            novo_num = "Valete"
        case "QUEEN":
            novo_num = "Dama"
        case "KING":
            novo_num = "Rei"
    match naipe:
        case "DIAMONDS":
            novo_naipe = "Ouros"
        case "HEARTS":
            novo_naipe = "Copas"
        case "CLUBS":
            novo_naipe = "Paus"
        case "SPADES":
            novo_naipe = "Espadas"
    return [novo_num, novo_naipe]






url = 'https://deckofcardsapi.com/api/deck/new/draw/?count=10'
r = requests.get(url)

if r.status_code == 200:
    for card in r.json()["cards"]:
        carta = traduzir(card["value"], card["suit"])
        carta.append(card["images"]["png"])
        enviar_carta(carta)

    mostrar_cartas()
