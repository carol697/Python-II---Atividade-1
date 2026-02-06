import random

class Personagem():
    def __init__(self,nome,vida):
        self.nome = nome
        self.vida = vida

    def atacar(self):
        return 10
    
    def ataque_critico(self):
            if random.randint (1,100) >= 50:
                 print (f"{self.nome} usa ataque crítico e causa dano dobrado")
                 return random.randint(1,100)*2
            else:
                print(f"{self.nome} usa ataque crítico!")
                return random.randint(1,100)
    
    def sofrer_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
        print (f"{self.nome} sofreu {dano} de dano. Vida agora: {self.vida}")

    def esta_vivo(self):
        return self.vida > 0
    
    def pocao_vida(self):
        if self.vida > 0:
            self.vida += 10
            print (f"{self.nome} usou poção de vida e recuperou 10 pontos!! Vida agora: {self.vida}")
                    
class Guerreiro (Personagem):
    def __init__(self, nome, vida, forca):
        super(). __init__(nome, vida)
        self.forca = forca
    def atacar(self):
            print(f"{self.nome} ataca com espada!")
            return self.forca
        
class Mago (Personagem):
    def __init__(self, nome, vida, mana):
        super(). __init__(nome, vida)
        self.mana = mana
    def atacar (self):
            if self.mana >= 10:
                self.mana -= 10
                print(f"{self.nome} lança magia! Mana restante: {self.mana}")
                return 25
            else: print (f"{self.nome} usa ataque fraco! Mana insuficiente.")
            return 5
            
class Arqueiro (Personagem):
    def __init__(self, nome, vida, flechas):
        super(). __init__ (nome, vida)
        self.flechas = flechas
    def atacar (self):
            if self.flechas >= 0:
                self.flechas -= 1
                print (f"{self.nome} lança flechas! Flechas restantes: {self.flechas}")
                return 10
            else: print ("Flechas insuficientes!! Não causou dano")
            return 0
    
# Criando Combate com 3 personagens:
    
def combate(p1,p2,p3):
    turno = 1

    while p1.esta_vivo() and p2.esta_vivo() and p3.esta_vivo():
        print (f"\n --- TURNO {turno}---")
        
        # p1 ataca p2:

        if p1.vida <= 50:
            dano = p1.ataque_critico()
            p2.sofrer_dano(dano)

        else:
            dano = p1.atacar()
            p2.sofrer_dano(dano)
        
        if not p2.esta_vivo():
            print(f"{p2.nome} foi derrotado!")
            break

        if p2.vida <= 10:
            p2.pocao_vida()

        turno += 1
        print (f"\n --- TURNO {turno}---") 
        
        #p2 ataca p1:

        if p2.vida <= 50:
            dano = p2.ataque_critico()
            p1.sofrer_dano(dano)

        else:
            dano = p2.atacar()
            p1.sofrer_dano(dano)
        
        if not p1.esta_vivo():
            print(f"{p1.nome} foi derrotado!")
            break

        if p1.vida < 10:
            p1.pocao_vida()

        turno += 1
        print (f"\n --- TURNO {turno}---")

        #p1 ataca p3:

        if p1.vida < 50:
            dano = p1.ataque_critico()
            p3.sofrer_dano(dano)

        else:
            dano = p1.atacar()
            p3.sofrer_dano(dano)
        
        if not p3.esta_vivo():
            print(f"{p3.nome} foi derrotado!")
            break

        if p3.vida < 10:
            p3.pocao_vida()

        turno += 1
        print (f"\n --- TURNO {turno}---")

        #p3 ataca p1:

        if p3.vida < 50:
            dano = p3.ataque_critico()
            p1.sofrer_dano(dano)

        else:
            dano = p3.atacar()
            p1.sofrer_dano(dano)
        
        if not p1.esta_vivo():
            print(f"{p1.nome} foi derrotado!")
            break

        if p1.vida < 10:
            p1.pocao_vida()

        turno += 1
        print (f"\n --- TURNO {turno}---")

        #p2 ataca p3:

        if p2.vida < 50:
            dano = p2.ataque_critico()
            p3.sofrer_dano(dano)

        else:
            dano = p2.atacar()
            p3.sofrer_dano(dano)
        
        if not p3.esta_vivo():
            print(f"{p3.nome} foi derrotado!")
            break

        if p3.vida < 10:
            p3.pocao_vida()

        turno += 1
        print (f"\n --- TURNO {turno}---")

        #p3 ataca p2:

        if p3.vida < 50:
            dano = p3.ataque_critico()
            p2.sofrer_dano(dano)

        else:
            dano = p3.atacar()
            p2.sofrer_dano(dano)
        
        if not p2.esta_vivo():
            print(f"{p2.nome} foi derrotado!")
            break

        if p2.vida < 10:
            p2.pocao_vida()

        turno += 1
            
    if p1.esta_vivo() and p2.esta_vivo():
        while p1.esta_vivo() and p2.esta_vivo():
            print (f"\n --- TURNO {turno}---")

            if p1.vida <= 50:
                dano = p1.ataque_critico()
                p2.sofrer_dano(dano)

            else:
                dano = p1.atacar()
                p2.sofrer_dano(dano)
        
            if not p2.esta_vivo():
                print(f"{p2.nome} foi derrotado!")
                print(f"{p1.nome} é o vencedor!!! Vida: {p1.vida}")
                break

            if p2.vida <= 10:
                p2.pocao_vida()

            turno += 1
            print (f"\n --- TURNO {turno}---") 

            if p2.vida <= 50:
                dano = p2.ataque_critico()
                p1.sofrer_dano(dano)

            else:
                dano = p2.atacar()
                p1.sofrer_dano(dano)
        
            if not p1.esta_vivo():
                print(f"{p1.nome} foi derrotado!")
                print(f"{p2.nome} é o vencedor!!! Vida: {p2.vida}")
                break

            if p1.vida < 10:
                p1.pocao_vida()

            turno += 1
    
    if p1.esta_vivo() and p3.esta_vivo():
        while p1.esta_vivo() and p3.esta_vivo():
            print (f"\n --- TURNO {turno}---")

            if p1.vida < 50:
                dano = p1.ataque_critico()
                p3.sofrer_dano(dano)

            else:
                dano = p1.atacar()
                p3.sofrer_dano(dano)
        
            if not p3.esta_vivo():
                print(f"{p3.nome} foi derrotado!")
                print(f"{p1.nome} é o vencedor!!! Vida: {p1.vida}")
                break

            if p3.vida < 10:
                p3.pocao_vida()

            turno += 1
            print (f"\n --- TURNO {turno}---") 

            if p3.vida < 50:
                dano = p3.ataque_critico()
                p1.sofrer_dano(dano)

            else:
                dano = p3.atacar()
                p1.sofrer_dano(dano)
        
            if not p1.esta_vivo():
                print(f"{p1.nome} foi derrotado!")
                print(f"{p3.nome} é o vencedor!!! Vida: {p3.vida}")
                break

            if p1.vida < 10:
                p1.pocao_vida()

            turno += 1
           
    if p2.esta_vivo() and p3.esta_vivo():
        while p2.esta_vivo() and p3.esta_vivo():
            print (f"\n --- TURNO {turno}---")

            if p2.vida < 50:
                dano = p2.ataque_critico()
                p3.sofrer_dano(dano)

            else:
                dano = p2.atacar()
                p3.sofrer_dano(dano)
        
            if not p3.esta_vivo():
                print(f"{p3.nome} foi derrotado!")
                print(f"{p2.nome} é o vencedor!!! Vida: {p2.vida}")
                break

            if p3.vida < 10:
                p3.pocao_vida()

            turno += 1
            print (f"\n --- TURNO {turno}---") 

            if p3.vida < 50:
                dano = p3.ataque_critico()
                p2.sofrer_dano(dano)

            else:
                dano = p3.atacar()
                p2.sofrer_dano(dano)
        
            if not p2.esta_vivo():
                print(f"{p2.nome} foi derrotado!")
                print(f"{p3.nome} é o vencedor!!! Vida: {p3.vida}")
                break

            if p2.vida < 10:
                p2.pocao_vida()

            turno += 1
         
guerreiro1 = Guerreiro("Orion", 150, 20)
mago1 = Mago("Saruman", 100, 80)
arqueiro1 = Arqueiro("Arrow", 80, 50)

combate(guerreiro1, mago1, arqueiro1)

