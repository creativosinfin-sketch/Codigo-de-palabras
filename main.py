meme_dict = {
    "LOL": "Una respuesta a algo chistoso.",
    "CRINGE": "Algo que causa incomodidad.",
    "ROFL": "Una respuesta a una broma (rodando por el suelo de la risa).",
    "SHEESH": "Expresion de sorpresa.",
    "CREEPY": "Algo que da miedo.",
    "AGGRO": "Ponerse agresivo de la nada",
    "SPOILER": "Contar el final de una pelicula",
    "CRUSH": "Alguien que te gusta mucho",
    "GHOSTING": "Ignorar a alguien de repente",
    "BAIT": "Un engaño para que alguien caiga en una trampa"
}

print("Bienvenido al diccionario. Escribe 5 palabras para conocer su significado.")
print("Escribe las palabras en MAYUSCULAS.")

for i in range(5):
    word = input("Escribe una palabra: ")

    if word in meme_dict.keys():
        print("Significado: " + meme_dict[word])
    else:
        print("Esa palabra no esta en el diccionario.")

print("Programa finalizado.")
