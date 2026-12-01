# Letter occurration magic

opput = input("Deal, give me your letters, i'll give you your stats: ")
opput2 = input("2nd step, sign with the counting letter: ")

i = 0
countin_character_occur = 0

# 5
while i < len(opput):
    current_character = opput[i]

    if current_character == opput2:
        countin_character_occur = countin_character_occur + 1
    i = i + 1

print(f"The char {opput2} occurs {countin_character_occur} times in the text {opput}!!!!!!!!!!!!!!!!!!!!!!")

# El finito