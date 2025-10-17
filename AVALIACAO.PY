




quant_aluno = int(input("Digite quantos alunos serão cadastrados? "))
i = 0
historico = []

while i < quant_aluno:
    i += 1
    nome = input(f"\nDigite o nome do {i}º aluno(a): ")
    notas = []
    for j in range(1, 4):
        nota = float(input(f"Digite a {j}ª nota do {nome}: "))
        notas.append(nota)

    aluno = {"nome": nome, "notas": notas}
    historico.append(aluno)

print("\nAlunos e notas cadastrados com sucesso 😊\n")

# calcular média e mostrar situação
for aluno in historico:
    calc_media = sum(aluno["notas"]) / len(aluno["notas"])


    print(f"""HISTÒRICO DO ALUNO""")
    
    print(f"Aluno: {aluno['nome']}")
    print(f"Média: {calc_media:.2f}")

    if calc_media < 5:
        print(f"Situação: REPROVADO")
    elif 5 <= calc_media < 7:
        print(f"Situação: RECUPERAÇÃO\n")
    else:
        print(f"Situação: APROVADO")

       
      

      