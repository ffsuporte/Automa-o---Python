import pyautogui as pg
import pandas as pd
import openpyxl
import os
import pyperclip

#  Variables

link = 'https://drive.google.com/drive/folders/149xknr9JvrlEnhNWO49zPcw0PW5icxga'

# Automação para abrir o chrome e navegar até a pasta no google drive

pg.PAUSE = 1
pg.press('win')
pg.write('chrome')
pg.press('enter')
pg.sleep(2)
pg.write(link)
pg.press('enter')


# Acessando a pasta no  google drive e fazendo download do arquivo

pg.sleep(5)
pg.click(x=3700, y=500, clicks=2)
pg.sleep(1)
pg.click(x=4658, y=503)
pg.sleep(1)
pg.click(x=4523, y=617) # Click para o download do arquivo excel
pg.sleep(15)
# Importando a base de dados

caminho_arquivo = os.path.join(r'C:\Users\f.d.fernandes\Downloads',r'Vendas - Dez.xlsx')
planilha = pd.read_excel(caminho_arquivo)
faturamento = planilha['Valor Final'].sum()
qtde_Produtos = planilha['Quantidade'].sum()

#  Entrando e  enviando um e-mail
pg.hotkey("ctrl" , 't')
pg.write('http://mail.google.com')
pg.sleep(1)
pg.press('enter')
pg.sleep(20)
pg.click(x=3114, y=302)
pg.sleep(3)
pg.click(x=4097, y=467)
pg.write('ffsuporte@gmail.com')
pg.press('tab')
pg.sleep(1)
pg.press('tab')
pyperclip.copy('Informações Diarias : Faturamento e total de produtos')
pg.hotkey('ctrl', 'v')
pg.sleep(1)
pg.press('tab')
pyperclip.copy(f'Informações:\nO faturamento total é de R$ {faturamento:,.2f} reais\nE o total é de produtos  de {qtde_Produtos:,} unidades\n\n\n Assinado:\nFernando Fernandes ')
pg.hotkey('ctrl', 'v')
pg.click(x=4032, y=1046)
pg.sleep(2)
pg.click(x=3992, y=290)