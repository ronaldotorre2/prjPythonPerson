def main():
    print("")
    print(".............................................")
    print("CALCULATE")
    print(".............................................")

    num1 = int(input("Digite o 1º number: "))
    num2 = int(input("Digite o 2º number: "))

    print("[1] Somar [2] Subtrair [3] Mutiplicar [4] Dividir")
    oper = int(input("Digite a opção desejada para o cálculo: "))
    res = calc(num1, num2, oper)
    print(f'Total: {res}')
    print(".............................................")


def calc(num1, num2, oper):
    res = 0

    if oper == 1:
        res = num1 + num2
    elif oper == 2:
        res = num1 - num2
    elif oper == 3:
        res = num1 * num2
    elif oper == 4:
        res = num1 / num2
    return res

main()