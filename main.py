# main.py
import os
from database import db, get_all, add_document, update_document, delete_document, get_document, seed_database
from inventory_data import RAW_MATERIALS, PERFUMES
from reports import export_to_csv
from datetime import datetime

# ANSI Color Codes (Elegante para Perfumería)
class Colors:
    PURPLE = '\033[95m'
    GOLD = '\033[93m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    PINK = '\033[38;5;206m' # Extended ANSI for Pink
    BOLD = '\033[1m'
    RESET = '\033[0m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_header(title):
    print(f"{Colors.PURPLE}{Colors.BOLD}\n--- {title} ---{Colors.RESET}")
    print(f"{Colors.PURPLE}" + "-" * (len(title) + 8) + f"{Colors.RESET}")

def menu_principal():
    print(f"{Colors.PURPLE}{Colors.BOLD}")
    print("    =========================================")
    print("    |      GALERÍA DE AROMAS - SISTEMA      |")
    print("    =========================================")
    print(f"{Colors.RESET}")
    print(f"{Colors.GOLD}1.  Gestionar Inventario (Insumos/Perfumes)")
    print(f"2.  Registrar Producción (Crear Lote)")
    print(f"3.  Registrar Venta")
    print(f"4.  Historial de Movimientos")
    print(f"5.  Exportar Reportes")
    print(f"6.  Salir{Colors.RESET}")
    print(f"{Colors.PURPLE}========================================={Colors.RESET}")

# --- INVENTORY MANAGEMENT ---

def gestionar_inventario():
    while True:
        clear_screen()
        show_header("GESTIÓN DE INVENTARIO")
        print(f"{Colors.BLUE}1. Ver Insumos (Materia Prima)")
        print(f"2. Ver Perfumes (Productos Terminados)")
        print(f"3. Agregar Nuevo Item")
        print(f"4. Actualizar Stock Manualmente")
        print(f"5. Volver{Colors.RESET}")
        
        opc = input("\nOpción:> ")
        
        if opc == '1':
            listar_items('raw_materials', "INSUMOS")
        elif opc == '2':
            listar_items('perfumes', "PERFUMES")
        elif opc == '3':
            agregar_item()
        elif opc == '4':
            actualizar_stock()
        elif opc == '5':
            break

def listar_items(collection, title):
    items = get_all(collection)
    show_header(title)
    if not items:
        print(f"{Colors.RED}No hay registros en {title}.{Colors.RESET}")
    else:
        for i in items:
            unit = i.get('unit', 'und')
            stock = i.get('stock', 0)
            print(f"ID: {i['id'][:5]} | {i['name']:<30} | Stock: {stock:>6} {unit}")
    input("\nPresione Enter para continuar...")

def agregar_item():
    show_header("AGREGAR NUEVO ITEM")
    tipo = input("¿Es (1) Insumo o (2) Perfume?: ")
    nombre = input("Nombre: ")
    stock = float(input("Stock Inicial: "))
    
    if tipo == '1':
        unidad = input("Unidad (ml/und): ")
        cat = input("Categoría: ")
        data = {"name": nombre, "stock": stock, "unit": unidad, "category": cat}
        add_document('raw_materials', data)
    else:
        precio = float(input("Precio de Venta: "))
        cat = input("Categoría: ")
        data = {"name": nombre, "stock": stock, "price": precio, "category": cat}
        add_document('perfumes', data)
    
    print(f"{Colors.GREEN}Item agregado con éxito.{Colors.RESET}")
    input()

def actualizar_stock():
    show_header("ACTUALIZAR STOCK")
    tipo = input("¿Tipo de item? (1) Insumo (2) Perfume: ")
    col = 'raw_materials' if tipo == '1' else 'perfumes'
    
    items = get_all(col)
    for idx, it in enumerate(items):
        print(f"{idx+1}. {it['name']} (Actual: {it['stock']})")
    
    sel = int(input("\nSeleccione el número: ")) - 1
    nuevo_stock = float(input("Nuevo Stock: "))
    
    update_document(col, items[sel]['id'], {"stock": nuevo_stock})
    print(f"{Colors.GREEN}Stock actualizado.{Colors.RESET}")
    input()

# --- PRODUCTION LOGIC ---

def registrar_produccion():
    clear_screen()
    show_header("REGISTRAR PRODUCCIÓN DE LOTE")
    perfumes = get_all('perfumes')
    
    if not perfumes:
        print(f"{Colors.RED}No hay perfumes registrados.{Colors.RESET}")
        input()
        return

    for idx, p in enumerate(perfumes):
        print(f"{idx+1}. {p['name']}")
    
    sel = int(input("\nSeleccione el perfume a producir: ")) - 1
    perfume = perfumes[sel]
    cantidad = int(input(f"¿Cuántas unidades de '{perfume['name']}' desea producir?: "))
    
    recipe = perfume.get('recipe', [])
    if not recipe:
        print(f"{Colors.RED}Este perfume no tiene una receta configurada.{Colors.RESET}")
        input()
        return

    # Check materials
    insumos = get_all('raw_materials')
    insumos_dict = {i['name']: i for i in insumos}
    
    can_produce = True
    for r in recipe:
        needed = r['amount'] * cantidad
        available = insumos_dict.get(r['material'], {}).get('stock', 0)
        if available < needed:
            print(f"{Colors.RED}Falta de material: {r['material']} (Necesario: {needed}, Disponible: {available}){Colors.RESET}")
            can_produce = False
    
    if can_produce:
        confirm = input(f"\n¿Confirmar producción de {cantidad} unidades? (s/n): ")
        if confirm.lower() == 's':
            # Deduct materials
            for r in recipe:
                new_stock = insumos_dict[r['material']]['stock'] - (r['amount'] * cantidad)
                update_document('raw_materials', insumos_dict[r['material']]['id'], {"stock": new_stock})
            
            # Add to perfume stock
            new_perfume_stock = perfume.get('stock', 0) + cantidad
            update_document('perfumes', perfume['id'], {"stock": new_perfume_stock})
            
            # Log movement
            mov = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "type": "PRODUCCION",
                "item": perfume['name'],
                "quantity": cantidad,
                "details": f"Lote de {cantidad} unidades producido."
            }
            add_document('history', mov)
            
            print(f"{Colors.GREEN}¡Producción completada con éxito!{Colors.RESET}")
    else:
        print(f"{Colors.RED}Producción cancelada por falta de insumos.{Colors.RESET}")
    
    input("\nPresione Enter para continuar...")

# --- SALES LOGIC ---

def registrar_venta():
    show_header("REGISTRAR VENTA")
    perfumes = get_all('perfumes')
    
    for idx, p in enumerate(perfumes):
        print(f"{idx+1}. {p['name']} (Stock: {p['stock']}) | Precio: ${p['price']}")
        
    sel = int(input("\nSeleccione producto: ")) - 1
    p = perfumes[sel]
    cant = int(input("Cantidad a vender: "))
    
    if p['stock'] >= cant:
        new_stock = p['stock'] - cant
        update_document('perfumes', p['id'], {"stock": new_stock})
        
        mov = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": "VENTA",
            "item": p['name'],
            "quantity": cant,
            "total": cant * p['price']
        }
        add_document('history', mov)
        print(f"{Colors.GREEN}Venta registrada. Total: ${cant * p['price']}{Colors.RESET}")
    else:
        print(f"{Colors.RED}Stock insuficiente.{Colors.RESET}")
    input()

# --- MAIN LOOP ---

def main():
    # Initial seeding if needed
    if db:
        seed_database(RAW_MATERIALS, PERFUMES)
    
    while True:
        clear_screen()
        menu_principal()
        opc = input("\nSeleccione una opción:> ")
        
        if opc == '1':
            gestionar_inventario()
        elif opc == '2':
            registrar_produccion()
        elif opc == '3':
            registrar_venta()
        elif opc == '4':
            show_header("HISTORIAL DE MOVIMIENTOS")
            hist = get_all('history')
            for h in hist:
                print(f"[{h['date']}] {h['type']}: {h['item']} x {h['quantity']}")
            input("\nEnter para continuar...")
        elif opc == '5':
            show_header("EXPORTAR REPORTES")
            export_to_csv('raw_materials', get_all('raw_materials'), "inventario_insumos")
            export_to_csv('perfumes', get_all('perfumes'), "inventario_productos")
            export_to_csv('history', get_all('history'), "historial_movimientos")
            input()
        elif opc == '6':
            print(f"{Colors.PINK}Gracias por usar el sistema de Galería de Aromas. ¡Hasta pronto!{Colors.RESET}")
            break

if __name__ == "__main__":
    main()
