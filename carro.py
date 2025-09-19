# def cria funções 9ou métodos dentro da classe)
class Carro:
    marca = ""
    modelo = ""
    ano = 0
    cor = ""

    def buzinar(self):
        print("BI-BI")
    def ligar(self):
        print("PHAM PHAM BRRRRRRRRRR...")
    def acelerar(self):
        print("VRUMMMMMMM...")
    def freiar(self):
        print("NIIIIIIIII...")
    def desligar(self):
        print("VRUMMMMMM... PRRRRRR... TCHHHHH.")

c1 = Carro()
c1.marca = "Nissan"
c1.modelo = "Nissan GT3"
c1.ano = 2006
c1.cor = "Verde de Ben10"

print("Carro: ", c1.marca, "-", c1.modelo, "-", " Ano: ", c1.ano, " Cor: ", c1.cor)
c1.ligar()
c1.buzinar()
c1.acelerar()
c1.freiar()
c1.desligar()