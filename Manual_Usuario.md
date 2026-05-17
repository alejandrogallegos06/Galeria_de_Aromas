# Manual de Usuario - Galería de Aromas

## 1. Objetivo de la Aplicación
Gestionar de manera integral el inventario de materias primas y la producción de perfumes terminados, permitiendo un control preciso de existencias y ventas.

## 2. Requerimientos
*   Python 3.8 o superior.
*   Conexión a Internet.
*   Librería: `firebase-admin`.

## 3. Instalación
```bash
pip install firebase-admin
```

## 4. Funciones del Sistema

### 1. Gestionar Inventario
Permite administrar dos tipos de artículos:
*   **Insumos:** Materias primas como alcohol, esencias (medidas en ml) y frascos (unidades).
*   **Productos Terminados:** Perfumes listos para la venta (unidades).

### 2. Registrar Producción
Esta es la función principal para el área de producción:
1.  Seleccione el perfume a producir.
2.  El sistema verificará si hay suficientes insumos en bodega.
3.  Al confirmar, se descontarán los insumos automáticamente y se sumarán las unidades al stock de productos terminados.

### 3. Registrar Venta
Permite registrar la salida de perfumes por venta, actualizando el inventario final.

### 4. Historial de Movimientos
Consulta detallada de las producciones realizadas y las ventas efectuadas, con fechas y cantidades.

### 5. Exportar Reportes
Genera archivos CSV con el estado actual del inventario y el resumen de producción para auditorías.

## 5. Paleta de Colores del Sistema
El sistema utiliza una interfaz elegante basada en tonos:
*   **Púrpura/Lavanda:** Títulos y secciones principales.
*   **Dorado/Amarillo:** Opciones de menú y alertas.
*   **Verde Esmeralda:** Mensajes de éxito en producción.
*   **Rosa/Magenta:** Categorías de perfumes.
