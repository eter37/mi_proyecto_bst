# 🌳 Proyecto Árbol Binario en Python (MVC + Flask)

## 📘 INTEGRANTE

SANTIAGO RODRIGUEZ OSPINA

---

## ⚙️ Estructura del Proyecto

mi_proyecto_bst/
│
├── src/
│ ├── model/
│ │ ├── nodo.py
│ │ └── arbol_binario.py
│ ├── view/
│ │ └── console_view.py
│ ├── controller/
│ │ └── controller.py
│ ├── main.py # ejecución en modo consola
│ └── app.py # ejecución con API Flask
│
├── requirements.txt
└── README.md

---
## 🔹 Pruebas con la API Flask
Ejecuta el servidor:
python src/app.py

DE ESTA FORMA SE PUEDE PROBAR EL CRUD

Operación	Método	URL	Descripción
CREATE	POST	http://127.0.0.1:5000/insertar	Inserta un nuevo nodo. En el cuerpo JSON envía:
{"nombre": "Videos2025", "tipo": "carpeta"}

## READ	GET	http://127.0.0.1:5000/mostrar	Muestra el árbol en recorrido inorden.
## READ	GET	http://127.0.0.1:5000/buscar?nombre=Fotos	Busca un nodo por nombre.

## UPDATE	—	Se realiza como combinación de DELETE + POST.	
DELETE	DELETE	http://127.0.0.1:5000/eliminar?nombre=Videos2025	Elimina un nodo por nombre.
Cada endpoint devuelve un mensaje en formato JSON con el resultado de la operación.

## 🔹 Ejemplo de respuesta (para búsqueda)
Solicitud:
GET http://127.0.0.1:5000/buscar?nombre=Fotos
Respuesta:
{
  "nombre": "Fotos",
  "tipo": "Carpeta",
  "comparaciones": 3
}

## ▶️ Ejecución del Proyecto

### 🔹 1. Activar el entorno virtual
En la raíz del proyecto:

```bash
source .venv/bin/activate
(En Windows)
.venv\Scripts\activate
🔹 2. Instalar dependencias
pip install -r requirements.txt
🔹 3. Modo consola (main.py)
Ejecuta el programa principal:
python src/main.py
Verás:
El árbol impreso en formato ASCII.
Resultados de búsqueda con número de comparaciones.


🏁 Notas
Árbol inicial con 14 elementos entre carpetas y archivos.
