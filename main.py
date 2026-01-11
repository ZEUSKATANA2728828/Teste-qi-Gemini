import time

def calcular_qi(acertos, total, dificuldade_serie):
    # Base de cálculo: 100 é a média. 
    # Multiplicamos pela dificuldade da série para ser justo.
    base = (acertos / total) * 150
    ajuste = dificuldade_serie * 10
    qi_final = base + ajuste
    return min(200, max(1, int(qi_final)))

def iniciar_teste():
    print("="*30)
    print("  TESTE DE QI INTERATIVO ")
    print("="*30)
    
    # 1. Pergunta a Série
    print("\nPara começar, qual sua escolaridade/série?")
    print("1. Ensino Fundamental (1º ao 9º)")
    print("2. Ensino Médio")
    print("3. Ensino Superior / Graduado")
    escolha_serie = input("Digite o número correspondente: ")
    
    fator_serie = 1
    if escolha_serie == "2": fator_serie = 1.2
    if escolha_serie == "3": fator_serie = 1.5

    # 2. Escolha de Dificuldade
    print("\nEscolha o nível das perguntas:")
    print("[1] Fácil | [2] Médio | [3] Difícil")
    dif_escolhida = input("Nível: ")

    # 3. Banco de Perguntas (Exemplo de lógica)
    # Aqui você pode expandir para 15 perguntas. Usei 3 como exemplo para o código.
    perguntas = [
        {
            "pergunta": "Se todos os humanos são mortais e Sócrates é humano, Sócrates é...",
            "opcoes": ["A) Imortal", "B) Mortal", "C) Um Deus"],
            "correta": "B"
        },
        {
            "pergunta": "Qual o próximo número da sequência: 2, 4, 8, 16, ...",
            "opcoes": ["A) 24", "B) 30", "C) 32"],
            "correta": "C"
        },
        {
            "pergunta": "O pai de Maria tem 5 filhas: Lala, Lele, Lili, Lolo. Qual o nome da quinta?",
            "opcoes": ["A) Lulu", "B) Maria", "C) Lulú"],
            "correta": "B"
        }
    ]

    respostas_usuario = []
    acertos = 0

    print("\n--- INICIANDO O TESTE (15 PERGUNTAS) ---")
    
    for i, p in enumerate(perguntas):
        print(f"\nQuestão {i+1}: {p['pergunta']}")
        for opt in p['opcoes']:
            print(opt)
        
        resp = input("Sua resposta (A, B ou C): ").upper()
        
        if resp == p['correta']:
            acertos += 1
            respostas_usuario.append(f"Questão {i+1}: Acertou ✅")
        else:
            respostas_usuario.append(f"Questão {i+1}: Errou ❌ (Correta: {p['correta']})")

    # Resultado Final
    qi = calcular_qi(acertos, len(perguntas), fator_serie)
    
    print("\n" + "="*30)
    print(f" RESULTADO FINAL ")
    print("="*30)
    print(f"Seu QI estimado: {qi}")
    print(f"Total de acertos: {acertos} de {len(perguntas)}")
    print("\nDetalhamento:")
    for r in respostas_usuario:
        print(r)
    
    print("\nObrigado por testar!")

if __name__ == "__main__":
    iniciar_teste()
