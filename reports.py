# reports.py
import csv
from datetime import datetime

def export_to_csv(collection_name, data, filename_prefix="reporte"):
    """Exports data to a CSV file."""
    if not data:
        print(f"No hay datos para exportar de {collection_name}.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{filename_prefix}_{collection_name}_{timestamp}.csv"

    try:
        # Get keys from the first dictionary
        keys = data[0].keys()
        
        with open(filename, 'w', newline='', encoding='utf-8') as output_file:
            dict_writer = csv.DictWriter(output_file, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(data)
        
        print(f"Reporte exportado exitosamente: {filename}")
    except Exception as e:
        print(f"Error al exportar reporte: {e}")
