# 📦 Sistema de Gestión de Bodega "LogiPy"
**Desarrollado por:** Jose David Reyes Roa  
**Institución:** Duoc UC (Ingeniería en Informática)

## 📝 Descripción
LogiPy es una solución de software desarrollada en Python diseñada para optimizar el control de inventarios en entornos de logística y almacenamiento. El sistema permite gestionar el flujo de productos (entradas/salidas), monitorear niveles críticos de stock y generar reportes administrativos.

## 🛠️ Características Técnicas
* **Persistencia de Datos:** Implementación de manejo de archivos **JSON** para asegurar que la información se mantenga íntegra entre sesiones.
* **Análisis y Reportabilidad:** Integración con la librería **Pandas** para la exportación de inventarios a formato Microsoft Excel (.xlsx).
* **Algoritmo de Alerta:** Sistema automático de detección de "Stock Bajo" (Reposición urgente < 5 unidades).
* **Robustez Operativa:** Manejo de excepciones (`try-except`) para prevenir errores de ejecución ante entradas de datos inválidas.
* **Sistema de Rollback:** Función de "Deshacer" para revertir el último cambio en caso de error humano en el ingreso de datos.

## 🚀 Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Librerías:** Pandas, Openpyxl, JSON.
* **Control de Versiones:** Git / GitHub.

## 📋 Requisitos e Instalación
1. Clonar el repositorio: `git clone https://github.com/tu-usuario/Sistema-Gestion-Bodega-LogiPy.git`
2. Instalar dependencias: `pip install pandas openpyxl`
3. Ejecutar el sistema: `python LogiPy.py`
