# Análisis del Negocio y Proceso - Galería de Aromas

## 1. Investigación del Negocio
*   **Nombre del Negocio:** Galería de Aromas
*   **Giro Comercial:** Perfumería Artesanal y Distribución.
*   **Productos/Servicios:** Perfumes personalizados, fragancias ambientales, aceites esenciales y kits de producción.

## 2. Descripción del Problema
La perfumería requiere un control estricto sobre la **producción** y el **inventario**. Actualmente, la falta de un sistema digital provoca:
*   **Descontrol de Materia Prima:** No se sabe con exactitud cuánto alcohol o esencia queda tras cada lote de producción.
*   **Dificultad en el Costeo:** Es difícil calcular el costo de un perfume si no se registran las mermas y el uso exacto de insumos.
*   **Falta de Trazabilidad:** No hay un registro de cuándo se produjo un lote específico y qué ingredientes se utilizaron.
*   **Sincronización:** Los datos de inventario deben estar disponibles para los encargados de producción y ventas en tiempo real.

## 3. Proceso Propuesto
1.  **Gestión de Inventario:** Registro de insumos (esencias, envases, fijadores) y productos terminados.
2.  **Registro de Producción:** Al crear un lote de perfumes, el sistema descuenta automáticamente la materia prima utilizada.
3.  **Gestión de Ventas:** Registro de salida de productos terminados.
4.  **Alertas de Reabastecimiento:** Notificación cuando los niveles de stock de insumos críticos son bajos.

## 4. Algoritmo de la Solución (Pseudocódigo)
```
Inicio
  Conectar a Base de Datos (Firebase)
  Cargar Catálogo de Insumos y Productos
  Mientras la aplicación esté abierta:
    Mostrar Menú Principal
    Si Opción = 1: Gestionar Inventario (CRUD de Insumos/Productos)
    Si Opción = 2: Registrar Producción (Consumo de insumos -> Entrada de producto)
    Si Opción = 3: Registrar Venta (Salida de producto terminado)
    Si Opción = 4: Ver Historial de Movimientos
    Si Opción = 5: Exportar Reportes (Existencias y Producción)
    Si Opción = 6: Salir
Fin
```

## 5. Propuesta de Solución
Desarrollar una aplicación en Python con **Firebase Firestore** centrada en la trazabilidad de la producción. El sistema permitirá gestionar el ciclo de vida del perfume desde la materia prima hasta la venta final, asegurando que el inventario esté siempre actualizado.

## 6. Beneficios de la Automatización
*   **Precisión en Insumos:** Control exacto de mililitros y unidades.
*   **Eficiencia Operativa:** Reducción del tiempo en la toma de inventarios manuales.
*   **Visibilidad Total:** Acceso remoto a los niveles de stock y ritmos de producción.
*   **Escalabilidad:** Capacidad para manejar cientos de fragancias y componentes sin perder el orden.
