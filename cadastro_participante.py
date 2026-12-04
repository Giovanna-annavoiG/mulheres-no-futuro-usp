print("=== Cadastro - Mulheres no Futuro ===\n")

# Coleta dos dados da participante
nome = input("Digite seu nome: ").strip()
idade = int(input("Digite sua idade: "))  # Converte a entrada de texto para inteiro
area_interesse = input("Digite sua área de interesse em tecnologia: ").strip()

# Exibição do resumo formatado
print("\n" + "=" * 35)
print("RESUMO DO CADASTRO")
print("=" * 35)
print(f"Nome: {nome}")
print(f"Idade: {idade} anos")
print(f"Área de interesse: {area_interesse}")
print("=" * 35)