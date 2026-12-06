# Calculadora de propina sencilla
print("=== Calculadora de cuenta ===")

nombre = input("¿Cómo te llamas? ")
cuenta = float(input("Total de la cuenta: "))
porcentaje = float(input("Porcentaje de propina (por ejemplo 10): "))
personas = int(input("¿Entre cuántas personas se divide? "))

propina = cuenta * porcentaje / 100
total = cuenta + propina
por_persona = total / personas

print()
print(f"Gracias, {nombre}.")
print(f"Propina: {propina}")
print(f"Total a pagar: {total}")
print(f"Cada persona paga: {por_persona}")