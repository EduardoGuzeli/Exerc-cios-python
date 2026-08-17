# Exercício 1
def somar(a:int, b:int) -> int:
    """
    Essa função serve para soa do n´meros inteiro
    """
    return a + b

print(somar(2, 3))


# Exercício 2
def quadrado(n1: int)-> int:
    """
   Essa função serve para calcular o quadrado de um número inteiro
    """
    return n1 ** 2
print(quadrado(5))


# Exercício 3
def soma_dos_quadrados(n1:int, n2:int) -> int:
    """
   Essa função pega dois numeros e multiplica o quadrados deles e após isso faz uma soma deles
    """
    return n1 ** 2 + n2 ** 2
print(soma_dos_quadrados(2, 3))


# Exercício 4
def media(numero1:float, numero2:float, numero3:float) -> float:
    """
    Essa função serve para calcular uma media aritmética das notas
    """
    return (numero1 + numero2 + numero3) / 3
print(f"{media( 10,  6, 8):.2f}")

# Exercício 5
def calcular_salario(salario=1000):
    """
    Essa função serve para calcular o aumento de um salario se ele for maior que 2000 aumenta 7%
    caso seja menor que 2000 ele recebe um aumento de 15%
    """
    if salario > 2000:
        salario = salario * 1.07
    else:
        salario = salario * 1.15
    return salario
print(calcular_salario())

# Exercício 6
def soma_divisores(numero01: int = 15):
    """
    Essa função recebe um valor inteiro
    e retorna o somatório dos divisores desse número
    """
    total: int = 0
    for i in range(1, numero01+1):
        if numero01 % i == 0:
            total += i
    return total

print(soma_divisores())

# Exercício 7
def mostrar_informacoes(nome: str ="Eduardo", idade: int = 18, cidade: str = "São Paulo") -> None:
    """
    Essa função serve para formatar as informações e printar formatado
    """
    print(f"Nome: {nome}, Idade: {idade}, Cidade: {cidade}")

mostrar_informacoes()

# Exercício 8
def calcular_area_retangulo(base:float = 1, altura:float = 1) -> float:
    return base * altura / 2
base = int(input('Base: '))
altura = int(input('Altura: '))
area = calcular_area_retangulo(base, altura)
print(f'Area do retangulo: {area}')


# Exercício 9
def soma(a: float=1, b: float=1) -> float:
    """"""
    return a + b
a = float(input('Primeiro valor: '))
b = float(input('Segundo valor: '))
print(f"A soma dos números é {soma(a, b)}")


# Exercício 10
def enviar_email(destinatario: str, assunto: str = "Sem assunto", corpo: str = "") -> None:
    """Função que recebe informações para enviar um email."""
    print('-' * 30)
    print(f'Destinatário: {destinatario}')
    print(f'Assunto: {assunto}')
    print(f'Corpo: {corpo}')


d = input('Informe o destinatário: ')
a = input('Informe o assunto: ')
c = input('Informe o corpo: ')

enviar_email(d)
enviar_email(d, a)
enviar_email(d, a, c)

# Exercício 11
def concatenar_strings(string1: str, string2: str, separador: str) -> str:
    """Retorna a concatenação de duas strings."""
    return string1 + string2 + separador
a = input('Informe a primeira string: ')
b = input('Informe a segunda string: ')

opcao = input('Deseja informar um separador? s/n)').upper()
if opcao == "S":
    s = input('Digite o Separador: ')
    print(concatenar_strings(a, b, s))
else:
    print(concatenar_strings(a, b))

# Exercício 12
def comprar_produto(produto: str = 'Produto desconhecido', quantidade: int = 1) -> str:
    return f'O produto comprado foi {produto} e a quantidade foi de {quantidade} itens.'

print(comprar_produto())
print(comprar_produto(quantidade=5, produto='Celular'))

# Exercício 13
def exibir_itens(itens:list=[]):
    itens.append(2)

lista = ['banana', 'maça', 'laranja']
exibir_itens()
print(lista)