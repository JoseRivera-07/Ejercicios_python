
"""if (edad > 17):
    if genero == "m":
        print("eres mayor de edad y eres mujer")
    elif genero == "h":
        print("eres mayor de edad y eres hombre")
    else:
        print("eres mayor de edad y eres barbie")
elif (0 < edad < 18):
    if genero == "m":
        print("eres menor de edad y eres mujer")
    elif genero == "h":
        print("eres menor de edad y eres hombre")
    else:
        print("eres menor de edad y eres barbie")
else:
    print("error")"""



def mayoriaEdad(edad):
    if edad > 17:
        mayorEdad = True
        return mayorEdad
    elif 0 < edad < 18:
        mayorEdad = False
        return mayorEdad
    
def gen(genero):
    if genero == "h":
        gen = True
        return gen
    elif genero == "m":
        gen = False
        return gen
    else:
        pass

genero = "m"
edad = 17

gene = gen(genero)
eda = mayoriaEdad(edad)

if gene == True:
    gene = "Hombre"
elif gene == False:
    gene = "Mujer"

if eda == True:
        eda = "Mayor de edad"
elif eda == False:
        eda = "Menor de edad"
        
print(gene, eda)