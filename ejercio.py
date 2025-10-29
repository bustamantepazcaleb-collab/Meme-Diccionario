meme_dict_o_de_my_pais = {"IDK": " abreviatura para I dont Know o Yo no se", 
     "COMBI": "Es un bus chiquito para transportar personas en rutas fijas y cortas",
     "MOTOTAXI": "Es un vehiculo de transporte que es un moto pero atras tienen asientos."}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict_o_de_my_pais.keys():
    print("Advivinaste una palabra de un diccinario")
    # ¿Qué debemos hacer si se encuentra la palabra?
else:
    print("No esta en el diccionario, lo vamos a añadir")
    significado = input("Que significa la palabra que escrbiste")
    meme_dict_o_de_my_pais[word] = significado
    print("Ya se actualizo el diccionario")
    
    # ¿Qué hacer si no se encuentra la palabra?
