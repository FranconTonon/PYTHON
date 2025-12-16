print ('Hola Mundo!')

nombre = "Juan"
edad = 25 
altura = 1.77
estudiante = true 

# Nombrar variables 
edad_usuario = 21
nombre_completo = "Franco tonon"
total_ventas = 1000.00
if estudiante:
    print('Es estudiante universitario')
else:
    print('No es estudiante universitario')
    print('Su nombre es', nombre_completo)
print('Su edad es', edad_usuario)
print('Su altura es', altura)
print('El total de ventas es', total_ventas)


#Aritmeticos 
#operaciones matematicas basicas
a = 10
b = 3
suma = a + b
resta = a - b
multiplicacion = a * b
division = a / b
modulo = a % b
potencia = a ** b
#Imprimir resultados
print('Suma:', suma)
print('Resta:', resta)
print('Multiplicacion:', multiplicacion)
print('Division:', division)
print('Modulo:', modulo)
print('Potencia:', potencia)


 
#Comparacion 
a = 10
b = 3
print('a es igual a b:', a == b)
print('a es diferente de b:', a != b)
print('a es mayor que b:', a > b)
print('a es menor que b:', a < b)
print('a es mayor o igual que b:', a >= b)
print('a es menor o igual que b:', a <= b)
#Logicos
x = True
y = False
print('x y y:', x and y)
print('x o y:', x or y)
print('no x:', not x)
#Asignacion
c = 5
print('Valor inicial de c:', c)
c += 2
print ('Despues de c += 2:', c)
c -= 1
print ('Despues de c -= 1:', c)
c *= 3
print ('Despues de c *= 3:', c)
c /= 2
print ('Despues de c /= 2:', c)
c %= 4
print ('Despues de c %= 4:', c)
c **= 2
print ('Despues de c **= 2:', c)

#IF 
edad = 20
if edad <= 18:
    print('Eres mayor de edad')

#IF-ELSE
edad = 15
if edad >= 18:
    print('Eres mayor de edad')
else:
    print('Eres menor de edad')

#IF-ELIF-ELSE
calificacion = 85
if calification >=90:
    print('Excelente')
elif calificacion >=80:
    print('Muy bueno')
elif calificacion >=70:
    print('Bueno')
else:
    print('Necesita mejorar')

#FOR
frutas = ['manzana', 'banana', 'cereza']
for fruta in frutas:
    print('Me gusta la', fruta)

#WHILE
contador = 0
while contador < 5:
    print('Contador:', contador)
    contador += 1

#BREAK
contador = 0
while True:

    print(contador)
    contador += 1


    if contador == 5:
        break

#CONTINUE
for numero in range(10):
    if numero % 2 == 0:
        continue
    print('Numero impar:', numero)

#PASS
for i in range(5):
    pass

