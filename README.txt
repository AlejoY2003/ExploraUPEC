
Explora UPEC - Web interactiva (Flask) - versión final

Cómo ejecutar:
1) Crear un entorno virtual (recomendado):
   python -m venv venv
   source venv/bin/activate   (Linux/Mac)  - o -  venv\Scripts\activate (Windows)
2) Instalar dependencias:
   pip install -r requirements.txt
3) Ejecutar:
   python app.py
4) Abrir en el navegador: http://127.0.0.1:5000

Estructura del proyecto:
explora_upec_final/
├── app.py
├── requirements.txt
├── templates/
│   ├── index.html
│   └── punto.html
├── static/
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   └── map.js
│   └── images/
│       ├── MAPA UNIVERSIDAD.png   <-- reemplaza por croquis real (2048x1162)
│       ├── logo.jpg               <-- reemplaza por logo real (logo.jpg)
│       ├── principal.jpeg
│       ├── edificio uno.jpeg
│       ├── edificio dos.jpeg
│       ├── edificio tres.jpeg
│       ├── edificio cuatro.jpeg
│       ├── postgrado.jpeg
│       ├── laboratorio.jpeg
│       ├── auditorio.jpeg
│       ├── coliseo.jpeg
│       └── gastrolab.jpeg
