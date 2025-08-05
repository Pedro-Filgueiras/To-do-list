from tkinter import *

def mudar_cor(botao):
    cor_atual = botao['bg']
    nova_cor = "lightgreen" if cor_atual != "lightgreen" else "#fff"
    botao.config(bg=nova_cor)


#Configuração do to_do
to_do = Tk()
to_do.title('Lista de afazeres')
to_do.geometry('300x500')
to_do.config(bg='#E9FF3D')

#Adição do título da página
titulo = Label(to_do, text='To-do list', bg='#D2E048', fg = '#C20035', font=('arial',30,'bold'))
titulo.place(width=300,height=40)

#Adição dos botões
botao_1 = Button(to_do, bg='#fff', command=lambda: mudar_cor(botao_1))
botao_1.place(x=20,y=60,width=50,height=50)

botao_2 = Button(to_do, bg='#fff', command=lambda: mudar_cor(botao_2))
botao_2.place(x=20,y=130,width=50,height=50)

botao_3 = Button(to_do, bg='#fff', command=lambda: mudar_cor(botao_3))
botao_3.place(x=20,y=200,width=50,height=50)

#adição do espaço para digitação
txt_1 = Text(to_do,bg='#D2E048',fg='#007839',font=('arial',10,'bold'))
txt_1.place(x=100,y=60,width=150,height=50)

txt_2 = Text(to_do,bg='#D2E048',fg='#007839',font=('arial',10,'bold'))
txt_2.place(x=100,y=130,width=150,height=50)

txt_3 = Text(to_do,bg='#D2E048',fg='#007839',font=('arial',10,'bold'))
txt_3.place(x=100,y=200,width=150,height=50)

to_do.mainloop()