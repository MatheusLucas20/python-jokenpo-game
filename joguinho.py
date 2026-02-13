import random

def linha(txt):
    print('~' * len(txt))


def jogar(titulo):
    opc = ['pedra', 'papel', 'tesoura']
    
    while True:

            pc = random.choice(opc)
            print(f"cola = '{pc}'")
            print()
            print("Pedra, Papel, Tesoura ou 'sair'")
            id = input("Escolha: ").lower().strip()
            
            
            if id == 'sair':
                    print("Encenrrando programa...")
                    break
            elif id not in opc:
                    linha(titulo)
                    print("erro 400, digite somente o que pede")
                    linha(titulo)
                    continue


            if id == pc:
                    linha(titulo)
                    print("Empate")
                    linha(titulo)
                    
            elif(id == 'pedra' and pc == 'tesoura') or \
                (id == 'papel' and pc == 'pedra') or \
                (id == 'tesoura' and pc == 'papel'):
                        
                    linha(titulo)
                    print("Parabéns, Você ganhou!!!")
                    linha(titulo)
            else:
                    linha(titulo)
                    print("Infelizmente perdeu")
                    linha(titulo)
                    
if __name__=='__main__':
    
        t = '   JOGO PEDRA, PAPEL OU TESOURA  '
        
        
        linha(t)        
        print(t)
        linha(t)
        
     
        jogar(t)
