menu_principal = """

============
CALCULADORA
============

1 - Soma
2 - Subtração
3 - Multiplicação
4 - Divisão
5 - Sair


Escolha uma opção: """

def soma (a: float, b: float) -> float:
    return a+b
def subtracao(a: float, b: float) -> float:
    return a-b
def multiplicacao(a: float, b: float) -> float:
    return a*b
def divisao (a: float, b: float) -> float:
    return a/b
 
def main():
    """Função principal do programa"""
    
    op = int(input(menu_principal))
    
    while op !=5:
        
        if op == 1:
            a = float(input("Digite o primeiro número:"))
            b = float(input("Digite o segundo número:"))
            print(f"Resultado: {soma(a, b)}")
            
        elif op == 2:
            a = float(input("Digite o primeiro número:"))
            b = float(input("Digite o segundo número:"))
            print(f"Resultado: {subtracao(a, b)}")
        elif op == 3:
            a = float(input("Digite o primeiro numero:"))
            b = float(input("Digite o segundo número:"))
            print(f"Resultado: {multiplicacao(a, b)}")
        elif op == 4:
            a = float(input("Digite o primeiro número:"))
            
            b = 0.0
            while 0.0==b:
                b = float(input("Digite o segundo número, diferente de zero:"))
                
                print(f"Resultado: {divisao(a, b)}")
                
        else:
            print("Opcão inválida. Tnete novamente.")
            
        op = int(input(menu_principal))
        
        
if __name__ == "__main__":
    main()
