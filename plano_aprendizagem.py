# Coleta das informações da participante
nome = input("Digite seu nome: ").strip()
idade = int(input("Digite sua idade: "))
horas_estudo = int(input("Quantas horas por semana pretende estudar? "))

# Cálculo da idade no próximo ano
idade_proximo_ano = idade + 1

# Exibição do resumo e mensagem
print("\n--- Meu plano de aprendizagem ---")
print(f"Nome: {nome}")
print(f"Idade atual: {idade} anos")
print(f"Idade no próximo ano: {idade_proximo_ano} anos")
print(f"Horas de estudo por semana: {horas_estudo}")
print("\nContinue aprendendo e explorando novas possibilidades na tecnologia!")