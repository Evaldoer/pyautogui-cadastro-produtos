import pyautogui
import time
pyautogui.PAUSE = 0.5

# pyautogui -> fazer automações com python
# pyautogui.click -> clicar em algum lugar
# pyautogui.press -> apertar uma tecla
# pyautogui.write -> escrever um texto
# pyautogui.hotkey -> apertar uma combinação de teclas

# Passo 1: Entar no sistama da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
# abrir o navegador (chrome)
# Abrir o menu iniciar e digitar "Edge"
pyautogui.press("win")
pyautogui.write("Edge")
pyautogui.press("enter")

# Digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# esperar a pagina carregar
time.sleep(3)

# passo 2: fazer login
pyautogui.click(x=629, y=453)
pyautogui.write("evaldorode@gmail.com")

# preencher a senha
pyautogui.press("tab")
pyautogui.write("123456")

# botão logar
pyautogui.press("tab")
pyautogui.press("enter")

# esperar de 3s
time.sleep(3)


# passo 3: Importar a base de dados
import pandas

tabela = pandas.read_csv("produtos.csv")

print(tabela)

# passo 4: cadastrar um produto
for linha in tabela.index: # para cada linha na tabela
    pyautogui.click(x=691, y=303)

    codigo = tabela.loc[linha,  "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab") # passar para o proximo campo
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)

    pyautogui.press("tab") # passar para o proximo campo
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab") # passar para o proximo campo
    categoria = str(tabela.loc[linha, "categoria"]) # string = texto -> str()
    pyautogui.write(categoria)

    pyautogui.press("tab") # passar para o proximo campo
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab") # passar para o proximo campo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab") # passar para o proximo campo
    obs = str(tabela.loc[linha, "obs"])
    

    if obs != "nan": # se tiver alguma observação
        pyautogui.write(obs)

    pyautogui.press("tab") # passar para o proximo campo
    pyautogui.press("enter") # clicar no botão de adicionar produto

    pyautogui.scroll(10000) 

# passo 5: repetir o cadastro para todos os produtos da base de dados

