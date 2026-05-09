class NumerosRomanos:

    
#Test 1
    #@staticmethod
    #def convertir_a_romano(numero):
    #    return "I"

#Test 2
    #@staticmethod
    #def convertir_a_romano(numero):
    #    if numero == 1:
    #        return "I"
    #    if numero == 2:
    #        return "II"


#Test 3
    #@staticmethod
    #def convertir_a_romano(numero):
    #    if numero == 1:
    #        return "I"
    #    if numero == 2:
    #        return "II"
    #    if numero == 3:
    #        return "III"    

#Test 4
    #@staticmethod
    #def convertir_a_romano(numero):
    #    if numero == 4:
    #        return "IV"
    #    return "I" * numero #Acá hubo un refactor!
    
#Test 5
    #@staticmethod
    #def convertir_a_romano(numero):
    #    if numero == 5:
    #        return "V"
    #    if numero == 4:
    #        return "IV"
    #    return "I" * numero

#Test 6
    #MAPA = [
    #    (5, "V"),
    #    (4, "IV"),
    #    (1, "I")
    #]

    #@staticmethod
    #def convertir_a_romano(numero):
    #    resultado = ""
    #    for valor, simbolo in NumerosRomanos.MAPA:
    #        while numero >= valor:
    #            resultado += simbolo
    #            numero -= valor
    #    return resultado

#Test 7
    MAPA = [
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I")
    ]

    @staticmethod
    def convertir_a_romano(numero):
        resultado = ""
        for valor, simbolo in NumerosRomanos.MAPA:
            while numero >= valor:
                resultado += simbolo
                numero -= valor
        return resultado