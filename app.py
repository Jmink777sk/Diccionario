meme_dict = { "CRINGE": "Algo excepcionalmente raro o embarazoso", "LOL": "Una respuesta común a algo gracioso", "SHEESH" : "Expresar ligera desaprobación", "CREEPY" : "Algo aterrador, siniestro, tétrico", "LMAO" : "Expresar que estas 'muriendo' de la risa, reacción a algo gracioso"}

word = input("¡Hola! A continuación, escribe una palabra que no entiendas, porfavor, hazlo totalmente con mayúsculas: ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Lo siento, aún no contamos con esa palabra.")
