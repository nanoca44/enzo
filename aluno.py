class aluno:
    nome = ""
    nota = 0

    def mostrarSituação(self):
        if self.nota >= 5:
            print(self.nome, "Foi aprovado")
        else:
            print(self.nome, "Foi reprovado")

a1 = aluno()
a1.nome = "Diego"
a1.nota = 3
a1.mostrarSituação()

a2 = aluno()
a2.nome = "Evelyn"
a2.nota = 10
a2.mostrarSituação()

a3 = aluno()
a3.nome = "Gabriela"
a3.nota = 10
a3.mostrarSituação()

a4 = aluno()
a4.nome = "Thayana"
a4.nota = 10
a4.mostrarSituação()

a5 = aluno()
a5.nome = "Felipe"
a5.nota = 1
a5.mostrarSituação()

a6 = aluno()
a6.nome = "Rogerio"
a6.nota = 5
a6.mostrarSituação()

a7 = aluno()
a7.nome = "Deivid"
a7.nota = 8
a7.mostrarSituação()

a8 = aluno()
a8.nome = "Gael"
a8.nota = 4
a8.mostrarSituação()