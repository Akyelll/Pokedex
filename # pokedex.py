# pokedex.py

# Base de dados simples
pokedex = {
    "pikachu": {
        "tipo": "Elétrico",
        "altura": 0.4,
        "peso": 6.0
    },
    "charmander": {
        "tipo": "Fogo",
        "altura": 0.6,
        "peso": 8.5
    },
    "bulbasaur": {
        "tipo": "Planta/Veneno",
        "altura": 0.7,
        "peso": 6.9
    },
    "squirtle": {
        "tipo": "Água",
        "altura": 0.5,
        "peso": 9.0
    }
}


def listar_pokemon():
    print("\nPokémon na Pokédex:")
    for pokemon in pokedex:
        print("-", pokemon.capitalize())


def buscar_pokemon(nome):
    nome = nome.lower()

    if nome in pokedex:
        dados = pokedex[nome]

        print("\n=== Pokédex ===")
        print("Nome:", nome.capitalize())
        print("Tipo:", dados["tipo"])
        print("Altura:", dados["altura"], "m")
        print("Peso:", dados["peso"], "kg")
    else:
        print("Pokémon não encontrado.")


def menu():
    while True:

        print("\n=== POKEDEX ===")
        print("1 - Listar Pokémon")
        print("2 - Buscar Pokémon")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            listar_pokemon()

        elif opcao == "2":
            nome = input("Digite o nome do Pokémon: ")
            buscar_pokemon(nome)

        elif opcao == "3":
            print("Encerrando Pokédex...")
            break

        else:
            print("Opção inválida.")


menu()