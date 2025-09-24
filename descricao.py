import tkinter as tk

def MostrarDescricao():
    janela = tk.Tk()
    janela.title("Descrição da Startup")
    janela.resizable(True, True)
    janela.geometry("1000x800")

    texto_descricao = tk.Label(janela, text="A LumiFin é uma startup fundada em 2025, especializada em soluções inteligentes para gerenciamento de banco \n" \
        "de dados. Com foco em performance, segurança e escalabilidade, oferecendo plataformas que automatizam rotinas complexas, \n" \
        "e garantem integridade dos dados em tempo real. Voltada para empresas que lidam com grandes volumes de \n" \
        "informação, a LumiFin transforma a gestão de dados em uma experiência ágil, confiável e estratégica.", font=("Arial", 16))
    
    imagem = tk.PhotoImage(file="C:\\Users\\MOBSP-041\\Downloads\\Design sem nome (1).png")
    label_imagem = tk.Label(janela, image=imagem)
    label_imagem.image = imagem  

    texto_descricao.pack(pady=(50,0))
    label_imagem.pack(pady=(50,0))

    janela.mainloop()  

if __name__ == "__main__":
    MostrarDescricao()
