import tkinter as tk
import mysql.connector

def Cargos():

    janela = tk.Tk()
    janela.title("Tabela de Cargos")
    janela.geometry("600x400")
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="escola",
        port=3307
    )

    cursor = conexao.cursor()
    cursor.execute("SELECT id_funcao, Validade, Carga_Horaria FROM cargo")
    cargos = cursor.fetchall()

    # Cabeçalhos
    headers = ["ID Função", "Validade", "Carga Horária"]
    for col, texto in enumerate(headers):
        tk.Label(janela, text=texto, font="Arial 10 bold", bg="#dfe6e9").grid(row=1, column=col, padx=10, pady=5)

    # Dados
    for i, cargo in enumerate(cargos, start=2):
        for j, valor in enumerate(cargo):
            tk.Label(janela, text=str(valor), bg="#f1f2f6").grid(row=i, column=j, padx=10, pady=2)

    cursor.close()
    conexao.close()

    imagem = tk.PhotoImage(file="C:\\Users\\MOBSP-041\\Downloads\\Design sem nome (2).png")
    label_imagem = tk.Label(janela, image=imagem).grid(row=5, column=col, padx=10, pady=5)

    janela.mainloop()
 
if __name__ == "__main__":
    Cargos()