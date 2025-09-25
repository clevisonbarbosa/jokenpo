import tkinter as tk
from tkinter import LabelFrame, Button, Label, PhotoImage
import random

# --------------------------
# Constantes
# --------------------------
OPCOES = ['pedra', 'papel', 'tesoura']

# --------------------------
# Funções
# --------------------------
def calcular_resultado(usuario, computador):
    if usuario == computador:
        return "EMPATE!"
    elif (usuario == 'pedra' and computador == 'tesoura') \
         or (usuario == 'papel' and computador == 'pedra') \
         or (usuario == 'tesoura' and computador == 'papel'):
        return "Você VENCEU!"
    return "EU VENCI!"

def jokenpo(escolha_usuario):
    escolha_computador = random.choice(OPCOES)
    resultado_texto = f"""
    Você: {escolha_usuario.upper()}
    Eu: {escolha_computador.upper()}

    Resultado: {calcular_resultado(escolha_usuario, escolha_computador)}
    """
    resultado.config(text=resultado_texto)

# --------------------------
# Interface gráfica
# --------------------------
janela = tk.Tk()
janela.title('Pedra, Papel, e Tesoura')
janela.geometry('500x200+700+200')

frame = LabelFrame(janela, text='Qual você escolhe?', padx=20, pady=20)
frame.pack()

icone_pedra = PhotoImage(file='images/pedra.png')
icone_papel = PhotoImage(file='images/papel.png')
icone_tesoura = PhotoImage(file='images/tesoura.png')

Button(frame, text='Pedra', command=lambda: jokenpo('pedra'), image=icone_pedra, compound=tk.LEFT).grid(column=1, row=1)
Button(frame, text='Papel', command=lambda: jokenpo('papel'), image=icone_papel, compound=tk.LEFT).grid(column=2, row=1)
Button(frame, text='Tesoura', command=lambda: jokenpo('tesoura'), image=icone_tesoura, compound=tk.LEFT).grid(column=3, row=1)

resultado = Label(frame, pady=15, padx=15, justify=tk.LEFT, font=("Arial", 12))
resultado.grid(column=0, row=2, columnspan=3)

janela.mainloop()
