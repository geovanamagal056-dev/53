# Cadastre pares nome e nota (0–10) repetidamente até o usuário digitar fim no nome.
# Ao final:
# mostre a quantidade de alunos;
# a média da turma;
# o melhor e o pior aluno (nome e nota).
# Desconsidere cadastros vazios e valide notas fora do intervalo.
alunos = []
while True:
    nome = input("Nome do aluno ou fim para encerrar: ").lower
    if nome.lower() == "fim":
        break
    nota = float(input("Digite sua nota: "))
    if 0 <= nota <= 10:
        alunos.append([nome, nota])
if alunos:
    soma = 0
    melhor = pior = alunos[0]
    for a in alunos:
        soma += a[1]
        if a[1] > melhor[1]:
            melhor = a
        if a[1] < pior[1]:
            pior = a
    media = soma / len(alunos)
    print(f"Quantidade: {len(alunos)}, Média: {media:.2f}, Melhor: {melhor[0]}({melhor[1]}), Pior: {pior[0]}({pior[1]})")
else:
    print("Nenhum aluno cadastrado.")