# Proyecto Landing Page Restaurante de Campo

Este proyecto es una **landing page full stack con Python + Flask**, diseñada para un **restaurante de campo estilo pulpería**.  
La aplicación combina una interfaz simple y visualmente atractiva con un backend modularizado que permite la **gestión de visitas, registros de usuarios, clics de WhatsApp y comentarios de clientes**.

## 🚀 Características principales

- **Frontend**
  - Header fijo y transparente con navegación fluida.
  - Sección de presentación con imagen estilo hero.
  - Slider con tarjetas de comidas, tragos y eventos.
  - Sección de comentarios de visitantes.
  - Footer con:
    - Botón de reservas por WhatsApp (mensaje automático).
    - Enlace a Instagram.
    - Formulario de dudas y consultas (nombre, email, teléfono, comentario).

- **Backend (Flask)**
  - Contadores de:
    - Visitas a la web.
    - Usuarios registrados mediante formulario.
    - Clicks en el botón de WhatsApp.
  - Almacenamiento temporal de comentarios en lista (futuro: base de datos).
  - Rutas modularizadas con **Blueprints**.
  - Preparado para escalar a una base de datos SQL.

## 📂 Estructura
(ver diagrama en documentación)

## ⚙️ Instalación
```bash
git clone <repositorio>
cd resto_landing
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
python app.py
