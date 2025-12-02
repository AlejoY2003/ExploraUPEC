from flask import Flask, render_template, url_for, abort
import json
app = Flask(__name__)

MAP_WIDTH = 2048
MAP_HEIGHT = 1162

hotspots = [
  {
    "id": 1,
    "name": "EDIFICIO PRINCIPAL",
    "label": "EDIFICIO PRINCIPAL",
    "x": 1285,
    "y": 1015,
    "image": "principal.jpeg",
    "preview": "Administración · Contabilidad · Enfermería · Medicina · Talento Humano · Vinculación · Investigación · TIC’s · Bienestar Universitario",
    "has_extended": True
  },
  {
    "id": 2,
    "name": "EDIFICIO 1",
    "label": "EDIFICIO 1",
    "x": 945,
    "y": 805,
    "image": "edificio uno.jpeg",
    "preview": "Administración · Comercio · Administración Pública · Doctorado",
    "has_extended": True
  },
  {
    "id": 3,
    "name": "EDIFICIO 2",
    "label": "EDIFICIO 2",
    "x": 1645,
    "y": 805,
    "image": "edificio dos.jpeg",
    "preview": "Posgrado · Centro de Idiomas · Multimedia · Club Conversacional",
    "has_extended": True
  },
  {
    "id": 4,
    "name": "EDIFICIO 3",
    "label": "EDIFICIO 3",
    "x": 650,
    "y": 805,
    "image": "edificio tres.jpeg",
    "preview": "Informática · Logística y Transporte · Enfermería · Nivelación",
    "has_extended": True
  },
  {
    "id": 5,
    "name": "EDIFICIO 4",
    "label": "EDIFICIO 4",
    "x": 1945,
    "y": 805,
    "image": "edificio cuatro.jpeg",
    "preview": "Agropecuaria · Alimentos · Computación · Turismo",
    "has_extended": True
  },
  {
    "id": 6,
    "name": "EDIFICIO DE POSGRADO",
    "label": "EDIFICIO DE POSTGRADO",
    "x": 285,
    "y": 900,
    "image": "postgrado.jpeg",
    "preview": "Posgrado · Tecnología Educativa · Emprendimiento · Comunicación · Radio y TV UPEC",
    "has_extended": True
  },
  {
    "id": 7,
    "name": "EDIFICIO 7",
    "label": "EDIFICIO 7",
    "x": 460,
    "y": 520,
    "image": "laboratorio.jpeg",
    "preview": "Ciencias Biológicas · Veterinaria · Biotecnología · Enfermería · Agroalimentario",
    "has_extended": True
  },
  {
    "id": 8,
    "name": "Auditorio",
    "label": "AuditorioL",
    "x": 1280,
    "y": 780,
    "image": "auditorio.jpeg",
    "preview": "Auditorio",
    "has_extended": False
  },
  {
    "id": 9,
    "name": "Coliseo 5 de abril",
    "label": "Coliseo 5 de abril",
    "x": 1810,
    "y": 205,
    "image": "coliseo.jpeg",
    "preview": "Coliseo 5 de Abril",
    "has_extended": False
  },
  {
    "id": 10,
    "name": "Gastrolab",
    "label": "Gastrolab",
    "x": 345,
    "y": 1095,
    "image": "gastrolab.jpeg",
    "preview": "Gastrolab",
    "has_extended": False
  },
  {
    "id": 11,
    "name": "Capilla",
    "label": "Capilla",
    "x": 200,
    "y": 520,
    "image": "capilla.jpg",
    "preview": "Capilla",
    "has_extended": False
  },
]

info_extendida = {
  1: """
<h3>EDIFICIO PRINCIPAL</h3>

<h4>SUBSUELO</h4>
<ul>
<li>Laboratorio de informática</li>
<li>Bodega</li>
</ul>

<h4>PLANTA BAJA</h4>
<ul>
<li>Control CCTV</li>
<li>Estadística y archivo</li>
<li>Secretaría y archivo</li>
<li>Procuraduría</li>
<li>Seguridad interna y externa</li>
<li>Secretaría General</li>
<li>Almacén Universitario</li>
<li>Dirección Financiera</li>
<li>Tesorería</li>
<li>Proveeduría y bodega</li>
<li>Sala biblioteca</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>Talento Humano</li>
<li>Infraestructura Física</li>
<li>Jefatura de Mantenimiento</li>
<li>Redes y Telecomunicaciones</li>
<li>Data Center</li>
<li>Laboratorio Clínico</li>
<li>Dispensario Médico</li>
<li>Centro Odontológico</li>
<li>Cultura y Comunicación</li>
<li>Bienestar Universitario</li>
<li>Auditorio</li>
<li>Hemeroteca</li>
<li>Información</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Investigación</li>
<li>Vicerrectorado</li>
<li>Dirección Académica</li>
<li>Comisión de Publicaciones</li>
<li>Planificación Institucional</li>
<li>Evaluación Interna</li>
<li>Salón de Evaluaciones</li>
<li>Sala de Reuniones</li>
<li>Dirección de Vinculación con la Colectividad</li>
</ul>

<h4>PISO 3</h4>
<ul>
<li>Rectorado</li>
<li>Consejo Superior Universitario</li>
<li>Cafetería</li>
</ul>
""",

  2: """
<h3>EDIFICIO 1</h3>

<h4>PLANTA BAJA</h4>
<ul>
<li>Laboratorios de informática 001 y 002</li>
<li>Aula 003</li>
<li>Sala de profesores FILTE COMESCH</li>
<li>Sala de profesores</li>
<li>Información</li>
<li>Laboratorio CDEAE–UPEC</li>
<li>Bodega</li>
<li>Sala de profesores</li>
<li>Escuela de Administración</li>
<li>Dirección de Administración</li>
<li>Aulas 011–012</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>Servidores</li>
<li>Aulas 101–112</li>
<li>Dirección de Comercio</li>
<li>Sala de profesores</li>
<li>Dirección de Administración</li>
<li>Sala de lectura</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Dirección de Administración Pública</li>
<li>Aulas 201–211</li>
<li>Sala de lectura</li>
<li>Dirección de Doctorado</li>
<li>Sala de reuniones Doctorado</li>
<li>Aula Doctorado 1</li>
</ul>
""",

  3: """
<h3>EDIFICIO 2</h3>

<h4>PLANTA BAJA</h4>
<ul>
<li>Laboratorio de informática</li>
<li>Información</li>
<li>Aulas 003–004</li>
<li>Laboratorio de Informática SNNA</li>
<li>Sala de docentes</li>
<li>Sala de reuniones</li>
<li>Coordinación SNNA</li>
<li>Guardianía</li>
<li>Sala de Docentes EDIA</li>
<li>Aulas 011–016</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>Coordinadores de Programas de Posgrado</li>
<li>Aulas 110–112</li>
<li>Planificación y Seguimiento Curricular Posgrado</li>
<li>Dirección de Posgrado</li>
<li>Aulas 104–105</li>
<li>Dirección de Escuela</li>
<li>Aulas 107–109</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Rooms 3–8</li>
<li>Professor’s Room</li>
<li>Centro de Idiomas</li>
<li>Laboratorios Multimedia 1 y 2</li>
<li>Conversational Club</li>
</ul>
""",

  4: """
<h3>EDIFICIO 3</h3>

<h4>PLANTA BAJA</h4>
<ul>
<li>Laboratorios de informática 001–004</li>
<li>Sala de reuniones</li>
<li>Sala de profesores</li>
<li>Información</li>
<li>Observatorio Binacional de Frontera</li>
<li>Dirección de Logística y Transporte</li>
<li>Laboratorio de Neuromarketing</li>
<li>Laboratorio de Innovación</li>
<li>Sala de profesores de Logística y Transporte</li>
<li>Aulas 010–015</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>Dirección de Escuela</li>
<li>Servidores</li>
<li>Aulas 101–112</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Dirección de Enfermería</li>
<li>Centro de Nivelación</li>
<li>Aulas 201–212</li>
<li>Dirección de Escuela</li>
</ul>
""",

  5: """
<h3>EDIFICIO 4</h3>

<h4>PLANTA BAJA</h4>
<ul>
<li>Directorio</li>
<li>Dirección de Agropecuaria</li>
<li>Aulas 1, 2 y 3</li>
<li>Sala de docentes de Alimentos</li>
<li>Sala de docentes de Agropecuaria</li>
<li>Archivo</li>
<li>Laboratorios de informática 8, 9 y 10</li>
<li>Sala de docentes de Turismo</li>
<li>Decanato</li>
<li>Sala de docentes de Computación</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>UPEC Microsoft Community</li>
<li>Dirección de Alimentos</li>
<li>Aulas 101–106</li>
<li>Dirección de Computación</li>
<li>Centro de Investigación y Networking</li>
<li>Aulas 107–112</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Aulas 208–214</li>
<li>Dirección de Turismo</li>
<li>Aulas 201–206</li>
</ul>
""",

  6: """
<h3>EDIFICIO DE POSGRADO</h3>

<h4>SUBSUELO</h4>
<ul>
<li>Comedor</li>
<li>Cocina</li>
<li>Bodegas</li>
<li>Lockers</li>
</ul>

<h4>PLANTA BAJA</h4>
<ul>
<li>Dirección de TIC’s</li>
<li>Soporte Técnico</li>
<li>Desarrollo de Software</li>
<li>Laboratorios 1, 2, 8, 9, 10 y 14</li>
<li>Bodega de TIC’s</li>
<li>Mantenimiento Técnico TIC’s</li>
<li>Equipos</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>Sala de trabajo docente</li>
<li>Unidad de Tecnología Educativa</li>
<li>Salón de reunión docente</li>
<li>Centro de Emprendimiento</li>
<li>Unidad de Tecnología Educativa</li>
<li>Asociación de Estudiantes</li>
<li>Asociación de Docentes UPEC</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Aulas 401–405</li>
<li>Sala de reuniones</li>
<li>Secretaría de Posgrado</li>
<li>Aula de clases en línea</li>
<li>Dirección de Posgrado</li>
<li>Subdirección Académica de Posgrado</li>
</ul>

<h4>PISO 3</h4>
<ul>
<li>Sala de Aprendizaje y Descubrimiento I y II</li>
<li>Sala de reuniones y encuentros</li>
<li>Atención al usuario</li>
<li>Sala de servicios en línea</li>
<li>Sala de aprendizaje colaborativo</li>
<li>Biblioteca</li>
<li>Archivo Histórico – Hemeroteca</li>
<li>Atención al usuario</li>
</ul>

<h4>PISO 4</h4>
<ul>
<li>Televisión Universitaria – Set 1 y Set 2</li>
<li>Comunicación y Relaciones Públicas</li>
<li>Radio Universitaria</li>
<li>OZIFEC</li>
<li>Comunicación y Relaciones Públicas</li>
</ul>
""",

  7: """
<h3>EDIFICIO 7</h3>

<h4>PLANTA BAJA</h4>
<ul>
<li>Laboratorio de análisis sensorial</li>
<li>Laboratorio de simulación clínica y destrezas (UCI)</li>
<li>Laboratorio de anatomía y morfofunción</li>
</ul>

<h4>PISO 1</h4>
<ul>
<li>Microbiología y Biotecnología</li>
<li>Laboratorio de diagnóstico veterinario</li>
<li>Oficina</li>
<li>Ciencias Biológicas</li>
<li>Análisis de suelos y aguas</li>
<li>Análisis de alimentos y control de calidad</li>
</ul>

<h4>PISO 2</h4>
<ul>
<li>Laboratorio de enfermería básica</li>
<li>Enfermería: laboratorios de obstetricia, quirófano y esterilización, pediatría</li>
<li>Laboratorio comunitario</li>
</ul>
"""
}


@app.route("/")
def index():
    return render_template("index.html", hotspots=hotspots, map_image="MAPA UNIVERSIDAD.png", logo="logo.jpg", map_width=MAP_WIDTH, map_height=MAP_HEIGHT)

@app.route("/punto/<int:pid>")
def punto(pid):
    hp = next((h for h in hotspots if h["id"]==pid), None)
    if not hp:
        abort(404)
    info = info_extendida.get(pid, "")
    return render_template("punto.html", hotspot=hp, logo="logo.jpg", info_larga=info)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
