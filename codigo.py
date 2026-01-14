import pyautogui
import time
import pandas

# pyautogui.click -> clica 
# pyautogui.write -> escreve
# pyautogui.press -> pressiona uma tecla
# pyautogui.hotkey -> combinações de teclas (atalho)

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.PAUSE = 0.5

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")

# esperar o site carregar
time.sleep(2)

# clicar no campo de email
pyautogui.click(x=786, y=763)

pyautogui.write("biolivia1206@icloud.com")
pyautogui.press("tab") # ir para o campo de senha
pyautogui.write("Usa1234567890!")
pyautogui.press("tab")
pyautogui.press("enter")

# fazer uma pausa maior para o site carregar

time.sleep(4)

# pip install pandas openpyxl

tabela = pandas.read_csv("produtos.csv") # ler o arquivo 
print(tabela)

for linha in tabela.index:

    # cadastrar 1 produto
    pyautogui.click(x=765, y=518)

    # codigo

    codigo = str(tabela.loc[linha, "codigo"])

    pyautogui.write(codigo)
    pyautogui.press("tab")

    # marca

    marca = str(tabela.loc[linha, "marca"])

    pyautogui.write(marca)
    pyautogui.press("tab")

    # tipo

    tipo = str(tabela.loc[linha, "tipo"])

    pyautogui.write(tipo)
    pyautogui.press("tab")

    # categpria

    categoria = str(tabela.loc[linha, "categoria"])

    pyautogui.write(categoria)
    pyautogui.press("tab")

    # preco

    preco = str(tabela.loc[linha, "preco_unitario"])

    pyautogui.write(preco)
    pyautogui.press("tab")

    # custo

    custo = str(tabela.loc[linha, "custo"])

    pyautogui.write(custo)
    pyautogui.press("tab")

    # obs

    obs = str(tabela.loc[linha, "obs"])

    if obs != "nan":
        pyautogui.write(obs)
        
    pyautogui.press("tab") # passar para o botao enviar
    
    pyautogui.press("enter")

    # voltar para o inicio ta tela
    pyautogui.scroll(5000)

   