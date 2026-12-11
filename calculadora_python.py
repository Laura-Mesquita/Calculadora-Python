import tkinter as tk
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")

visor = tk.Entry(
    janela,
    font=("Arial", 24),
    justify="right",)

visor.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

def inserir_um():
    visor.insert("end", "1")
botao1 = tk.Button(janela, text="1", font=("Arial", 18), width=5, height=2, command=inserir_um)
botao1.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")

def inserir_dois():
    visor.insert("end", "2")
botao2 = tk.Button(janela, text="2", font=("Arial", 18), width=5, height=2, command=inserir_dois)
botao2.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")

def inserir_tres():
    visor.insert("end", "3")
botao3 = tk.Button(janela, text="3", font=("Arial", 18), width=5, height=2, command=inserir_tres)
botao3.grid(row=1, column=2, padx=5, pady=5, sticky="nsew")

def inserir_quatro():
    visor.insert("end", "4")    
botao4 = tk.Button(janela, text="4", font=("Arial", 18),  width=5, height=2, command=inserir_quatro)
botao4.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")

def inserir_cinco():
    visor.insert("end", "5")   
botao5 = tk.Button(janela, text="5", font=("Arial", 18), width=5, height=2, command=inserir_cinco)
botao5.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

def inserir_seis():
    visor.insert("end", "6")
botao6 = tk.Button(janela, text="6", font=("Arial", 18), width=5, height=2, command=inserir_seis)
botao6.grid(row=2, column=2, padx=5, pady=5, sticky="nsew")

def inserir_sete():
    visor.insert("end", "7")
botao7 = tk.Button(janela, text="7", font=("Arial", 18), width=5, height=2, command=inserir_sete)
botao7.grid(row=3, column=0, padx=5, pady=5, sticky="nsew")

def inserir_oito():
    visor.insert("end", "8")
botao8 = tk.Button(janela, text="8", font=("Arial", 18), width=5, height=2, command=inserir_oito)
botao8.grid(row=3, column=1, padx=5, pady=5, sticky="nsew")

def inserir_nove():
    visor.insert("end", "9")
botao9 = tk.Button(janela, text="9", font=("Arial", 18), width=5, height=2, command=inserir_nove)
botao9.grid(row=3, column=2, padx=5, pady=5, sticky="nsew")

def inserir_zero():
    visor.insert("end", "0")
botao0 = tk.Button(janela, text="0", font=("Arial", 18), width=5, height=2, command=inserir_zero)
botao0.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")

def inserir(numero):
    visor.insert("end", str(numero))

def limpar():
    visor.delete(0, "end")

botao_c = tk.Button(janela, text ="C", font=("Arial", 18), width=5, height=2, command=limpar)
botao_c.grid(row=4, column=0)

def preparar_soma():
    global primeiro_numero, operacao
    primeiro_numero = visor.get()
    operacao = "+"
    visor.delete(0, "end")

botao_soma= tk.Button( janela, text="+", font=("Arial", 18), width=5, height=2, command=preparar_soma)
botao_soma.grid(row=1, column=3)

def preparar_subtracao():
    global primeiro_numero, operacao
    primeiro_numero = visor.get()
    operacao = "-"
    visor.delete(0, "end")

botao_subtracao = tk.Button(janela, text= "-", font=("Arial", 18), width=5, height=2, command=preparar_subtracao)
botao_subtracao.grid(row=2, column=3)

def preparar_multiplicacao():
    global primeiro_numero, operacao
    primeiro_numero = visor.get()
    operacao = "*"
    visor.delete(0, "end")

botao_multiplicacao = tk.Button(janela, text= "*", font=("Arial", 18), width=5, height=2, command=preparar_multiplicacao)
botao_multiplicacao.grid(row=3, column=3)

def preparar_divisao():
    global primeiro_numero, operacao
    primeiro_numero = visor.get()
    operacao = "/"
    visor.delete(0, "end")

botao_divisao = tk.Button(janela, text= "/", font=("Arial", 18), width=5, height=2, command=preparar_divisao)
botao_divisao.grid(row=4, column=3)


def calcular():
    global primeiro_numero, operacao
    
    segundo_numero = float(visor.get())
    primeiro_numero = float(primeiro_numero)
    if operacao == "+":
        resultado = primeiro_numero + segundo_numero
    elif operacao == "-":
        resultado = primeiro_numero - segundo_numero
    elif operacao == "*":
        resultado = primeiro_numero * segundo_numero
        
    elif operacao == "/":
        if segundo_numero == 0:
            visor.delete(0, "end")
            visor.insert("end", "Erro")
            return
        else:
            resultado = primeiro_numero / segundo_numero  
            
    visor.delete(0, "end")
    visor.insert("end", str(resultado))
    if resultado.is_integer():
        visor.delete(0, "end")
        visor.insert("end", str(int(resultado)))

botao_igual = tk.Button(janela, text= "=", font=("Arial", 18), width=5, height=2, command=calcular)
botao_igual.grid(row=4, column=2)

for linha in range(1, 5):
    janela.rowconfigure(linha, weight=1)
for coluna in range(4):
    janela.columnconfigure(coluna, weight=1)

janela.mainloop()