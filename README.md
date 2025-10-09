# 📌 Portafolio con Foro y Sistema de Login/Register (Flask + JSON)

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)  
[![Flask](https://img.shields.io/badge/Flask-2.x-green.svg)](https://flask.palletsprojects.com/)  
[![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)](LICENSE)  

Este proyecto es un **portafolio personal** con un **foro integrado** donde los usuarios pueden dejar reseñas y preguntas.  
El acceso al foro está protegido mediante un sistema de **registro e inicio de sesión** implementado con **Flask (Python)** y almacenamiento en **archivos JSON** en lugar de una base de datos SQL (ideal para pruebas locales).  

---

## 🚀 Características principales
- 🎨 Página de **portafolio personal** (presentación, perfil profesional, hobbies, proyectos).  
- 💬 **Foro de reseñas y preguntas** donde los usuarios registrados pueden dejar comentarios.  
- 🔑 Sistema de **Login y Registro** con contraseñas **hasheadas** usando Werkzeug.  
- 📂 Almacenamiento en **JSON local** (`users.json`, `posts.json`) — fácil de migrar a SQL.  
- 🌓 Interfaz **oscura y moderna** con HTML, CSS y Jinja2.  
- 🔒 Autenticación por **sesión**: solo usuarios logueados pueden publicar.  

---

## 📂 Estructura del proyecto

```bash
/portafolio-foro
│── app.py                # punto de entrada principal
│── requirements.txt       # dependencias del proyecto
│── config.py              # configuración de Flask (secret key, rutas de archivos)
│
├── /instance              # datos locales (NO exponer en repo público)
│     ├── users.json       # usuarios registrados
│     └── posts.json       # reseñas y preguntas
│
├── /project
│     ├── __init__.py      # crea la app Flask
│     ├── routes.py        # rutas (index, forum, login, register, logout)
│     ├── models.py        # definición de User y Post usando JSON
│     └── utils.py         # helpers (load_json, save_json, validaciones)
│
├── /templates             # vistas HTML con Jinja2
│     ├── base.html        # layout base (navbar, footer)
│     ├── index.html       # portafolio (perfil, hobbies, proyectos)
│     ├── forum.html       # foro (listar y publicar reseñas)
│     ├── login.html       # login de usuarios
│     └── register.html    # registro de usuarios
│
└── /static
      ├── /css
      │     └── style.css  # estilos globales (dark mode)
      ├── /js
      │     └── main.js    # scripts cliente (validaciones, animaciones)
      └── /img             # imágenes del portafolio
