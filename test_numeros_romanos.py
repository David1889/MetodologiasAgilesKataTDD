from numeros_romanos import NumerosRomanos

#Test 1
def test_1_devuelve_I():
    assert NumerosRomanos.convertir_a_romano(1) == "I"

#Test 2
def test_2_devuelve_II():
    assert NumerosRomanos.convertir_a_romano(2) == "II"

#Test 3
def test_3_devuelve_III():
    assert NumerosRomanos.convertir_a_romano(3) == "III"

#Test 4
def test_4_devuelve_IV():
    assert NumerosRomanos.convertir_a_romano(4) == "IV"

#Test 5
def test_5_devuelve_V():
    assert NumerosRomanos.convertir_a_romano(5) == "V"

#Test 6
def test_6_devuelve_VI():
    assert NumerosRomanos.convertir_a_romano(6) == "VI"

#Test 7
def test_9_devuelve_IX():
    assert NumerosRomanos.convertir_a_romano(9) == "IX"