pokedex = [
    "Bulbasaur",
    "Ivysaur",
    "Venusaur",
    "Charmander",
    "Charmeleon",
    "Charizard",
    "Squirtle",
    "Wartortle",
    "Blastoise",
    "Caterpie",
    "Metapod",
    "Butterfree",
    "Weedle",
    "Kakuna",
    "Beedrill",
    "Pidgey",
    "Pidgeotto",
    "Pidgeot",
    "Rattata",
    "Raticate",
    "Spearow",
    "Fearow",
    "Ekans",
    "Arbok",
    "Pikachu",
    "Raichu",
    "Sandshrew",
    "Sandslash",
    "Nidoran♀",
    "Nidorina",
    "Nidoqueen"
]

# a. Determine the length of this list.
print(len(pokedex))

# b. Using a positive index value (and the code you wrote in part a), print the Pokémon that is the last element of this list to the console.
print (pokedex[len(pokedex)-1])

# c. Find and print the Pokémon at index 17
print(pokedex[17])

# d. Find the Pokédex number of Pikachu, Raticate, Caterpie, and Squirtle using index(). Print their Pokédex number to the console in a full sentence. The first Pokémon, Bulbasaur, is assigned a number of 1 in the Pokédex, not 0.
print(pokedex.index("Pikachu") + 1)
print(pokedex.index("Raticate") + 1)
print(pokedex.index("Caterpie") + 1)
print(pokedex.index("Squirtle") + 1)

# e. Add Nidorino after Nidoqueen, as he is the next Pokémon in the list.
pokedex.append("Nidorino")

# f. Oh no! You forgot to add Nidoran (male) after Nidoqueen. Nidorino is an evolution of Nidoran, and comes after him. Insert Nidoran into the list of Pokémon.
pokedex.insert(pokedex.index("Nidorino"), "Nidoran(male)")

# g. A programmer friend of yours passes by your computer and hatches a sinister plan. They wait for you to leave your computer unattended, and they insert the Pokémon Trollizard at Pokédex number 12. Insert this pokemon into your Pokédex.
pokedex.insert(11, "Trollizard")

# h. Remove this Pokémon from your Pokédex using pop().
pokedex.pop(11)

# i. Create a new list called pokemon_sorted_by_alpha that sorts the Pokémon not by their Pokédex order, but by their lexicographical order. 
pokemon_sorted_by_alpha = sorted(pokedex)

print("Updated Pokédex:", pokedex)
print("Pokémon sorted alphabetically:", pokemon_sorted_by_alpha)

