text = input("Introduce tu frase: ")

cipher = ""

for char in text:
    # si son minúsculas
    if char.islower():
        if char == "z":
            cipher += "a"
        else:
            cipher += chr(ord(char) + 1)
    # si son mayúsculas
    elif char.isupper():
        if char == "Z":
            cipher += "A"
        else:
            cipher += chr(ord(char) + 1)
    # si son números
    elif char.isdigit():
        if char == "9":
            cipher += "0"
        else:
            cipher += chr(ord(char) + 1)
    # si son otros caracteres como espacio o simbolos, se dejan igual
    else:
        cipher += char

print("Frase encriptada:", cipher)

#descifrando que es gerundio
text = input("Introduce la frase encriptada: ")

decrypt = ""

for char in text:

    # si son minúsculas
    if char.islower():
        if char == "a":
            decrypt += "z"
        else:
            decrypt += chr(ord(char) - 1)

    # si son mayúsculas
    elif char.isupper():
        if char == "A":
            decrypt += "Z"
        else:
            decrypt += chr(ord(char) - 1)

    # si son números
    elif char.isdigit():
        if char == "0":
            decrypt += "9"
        else:
            decrypt += chr(ord(char) - 1)

    # si son otros caracteres como espacio o símbolos
    else:
        decrypt += char


print("Mensaje desencriptado:", decrypt)