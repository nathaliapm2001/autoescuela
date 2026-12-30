# 🚗 Autoescuela - Odoo 17

Módulo personalizado para Odoo 17 destinado a la gestión de autoescuelas,
profesores, alumnos y exámenes de conducción.

Proyecto académico desarrollado durante el segundo curso del Ciclo
Formativo de Grado Superior en Desarrollo de Aplicaciones Multiplataforma (DAM).

## 👩‍💻 Autora

**Nathalia Piñera**

## 🛠️ Tecnologías utilizadas

- Python 3
- Odoo 17
- PostgreSQL
- XML
- QWeb
- HTML y PDF
- Ubuntu Server 24 LTS
- Visual Studio Code
- Git y GitHub
- SSH
- pgAdmin 4
- Openpyxl

## 📋 Funcionalidades

- Gestión de autoescuelas, profesores, alumnos y exámenes.
- Relaciones entre modelos One2many, Many2one y Many2many.
- Cálculo automático de la antigüedad de los profesores.
- Generación automática de códigos de examen.
- Restricciones SQL para evitar DNI y matrículas duplicadas.
- Gestión de usuarios y permisos mediante los roles Gestor y Director.
- Vistas de formulario, listado y calendario.
- Búsqueda y agrupación de exámenes por tipo de carnet.
- Generación de informes mediante QWeb en HTML y PDF.
- Importación de registros desde archivos Excel (.xlsx).
- Visualización de relaciones mediante widgets many2many_tags.

## 📂 Estructura del proyecto

```text
autoescuela/
├── controllers/
├── data/
├── demo/
├── models/
├── reports/
├── security/
├── static/
│   └── description/
├── views/
├── .gitignore
├── __init__.py
├── __manifest__.py
├── autoescuelas_importacion.xlsx
└── README.md
```

## ⚙️ Instalación

1. Disponer de una instalación funcional de Odoo 17.
2. Clonar el repositorio dentro de un directorio de addons de Odoo.

```bash
git clone https://github.com/nathaliapm2001/autoescuela.git
```

3. Reiniciar el servicio de Odoo.
4. Activar el modo desarrollador.
5. Actualizar la lista de aplicaciones.
6. Buscar e instalar el módulo Autoescuela.
7. Asignar al usuario los permisos correspondientes.

Para generar informes PDF se necesita wkhtmltopdf.
Para importar archivos XLSX se necesita openpyxl.

## 🔐 Seguridad

El módulo dispone de dos grupos de usuarios:

- Gestor: gestión de profesores, alumnos y exámenes, con acceso
  de solo lectura a las autoescuelas.
- Director: acceso completo a los modelos del módulo.

## 🌿 Control de versiones

El desarrollo se ha organizado utilizando tres ramas:

- main: versión estable.
- develop: rama de integración.
- nathalia: rama de desarrollo individual.

La integración del código se ha realizado mediante Pull Requests.

## ✅ Estado del proyecto

Proyecto académico finalizado y probado en Odoo 17 sobre
Ubuntu Server 24 LTS.

Los datos utilizados para las pruebas son ficticios.


