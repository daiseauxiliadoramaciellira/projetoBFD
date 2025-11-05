nome = input("Digite o nome do aluno:")
n1 = float(input("Digite a primeira nota:"))
n2 = float(input("Digite a segunda nota:"))

media = (n1 + n2) / 2

print(f'O aluno {nome}, ficou com a média {media}')

if media >= 7:
    print("Aprovado!")
elif media <= 4:
    print("Reprovado!")
else:
    print("Recuperação!")