# PROYECTO: Sistema de Gestión de Bodega "LogiPy"
# Desarrollado por: Jose David Reyes Roa

import json
import pandas as pd

# --- FUNCION DE ARCHIVOS ---

def guardar_datos(inventario):
    with open("bodega_data.json", "w") as archivo:
        json.dump(inventario, archivo)
    print("💾 Datos guardados automáticamente.")

def cargar_datos():
    try:
        with open("bodega_data.json", "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {} # Si no hay archivo, empezamos vacío


def exportar_a_excel(inventario):
    if not inventario:
        print("❌ No hay datos para exportar.")
        return
    datos = [{"Producto": k, "Cantidad": v} for k, v in inventario.items()]
    df = pd.DataFrame(datos)
    df.to_excel("Reporte_Bodega.xlsx", index=False)
    print("📊 ¡Reporte Excel generado con éxito!")
    return

# --- INTERFAZ ---

def mostrar_menu():
    print("\n--- 📦 SISTEMA DE BODEGA LOGIPY ---")
    print("1. Registrar Entrada (Compra/Producción)")
    print("2. Registrar salida (Venta/Despacho)")
    print("3. Ver inventario completo")
    print("4. Alerta de stock bajo (Menos de 5)")
    print("5. Exportar datos a excel")
    print("6. Deshacer")
    print("7. Buscar producto")
    print("8. Salir")
    return input("Seleccione una opcion: ")

# --- LÓGICA PRINCIPAL ---

#Diccionario para guardar productos (Nombre: Cantidad)
inventario = {}

def main():
    inventario = cargar_datos()
    respaldo_inventario = inventario.copy()

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            nombre = input("Nombre del producto: ").capitalize()
            try:
                cantidad_input = input(f"Cantidad de {nombre} (solo numeros): ")
                cantidad = float(cantidad_input)
                respaldo_inventario = inventario.copy()
                inventario[nombre] = inventario.get(nombre, 0) + cantidad
                print(f"✅ {nombre}: actualizado con {cantidad} unidades/kg.")
                guardar_datos(inventario)
            except ValueError:
                print("❌ ERROR: Por favor, ingresa solo el número (sin 'kg' ni letras).")

        elif opcion == "2":
            nombre = input("Nombre del producto a despachar: ").capitalize()
            if nombre in inventario:
                try:
                    cantidad_salida = float(input(f"Cantidad de {nombre} que sale: "))
                    if cantidad_salida <= inventario[nombre]:
                        respaldo_inventario = inventario.copy()
                        inventario[nombre] -= cantidad_salida
                        print(f"📉 Salida registrada. Nuevo stock de {nombre}: {inventario[nombre]}")
                        guardar_datos(inventario)
                    else:
                        print(f"❌ ERROR: Stock insuficiente. Solo quedan {inventario[nombre]}.")
                except ValueError:
                    print("❌ ERROR: Ingresa solo números.")
            else:
                print(f"❌ El producto '{nombre}' no existe en la bodega.")


        elif opcion == "3":
            print("\n--- 📝 INVENTARIO ACTUAL ---")
            if not inventario:
                print("La bodega está vacía.")
            else:
                for prod, cant in inventario.items():
                    print(f"- {prod}: {cant} unidades/kg")

        elif opcion == "4":
            print("\n--- ⚠️ ALERTAS DE REPOSICIÓN ---")
            hay_alerta = False
            for prod, cant in inventario.items():
                if cant < 5:
                    print(f"❌ REPONER URGENTE: {prod} (Solo quedan {cant})")
                    hay_alerta = True
            if not hay_alerta:
                print("✅ Todo el stock está en niveles óptimos.")

        elif opcion == "5":
            exportar_a_excel(inventario)

        elif opcion == "6":
            if respaldo_inventario:
                inventario = respaldo_inventario.copy()
                guardar_datos(inventario)
                print("↩️ Último cambio deshecho. El inventario volvió a su estado anterior.")
            else:
                print("❌ No hay cambios recientes para deshacer.")

        elif opcion == "7":
            nombre = input("🔍 Ingrese el nombre del producto a consultar: ").capitalize()
            if nombre in inventario:
                print(f"📦 Stock actual de {nombre}: {inventario[nombre]} unidades/kg.")
            else:
                print(f"❌ El producto '{nombre}' no se encuentra en el registro.")

        elif opcion == "8":
            print("Saliendo del sistema... ¡Buen turno!")
            break

        else:
            print("Opcion invalida, intente nuevamente.")

if __name__ == "__main__":
    main()