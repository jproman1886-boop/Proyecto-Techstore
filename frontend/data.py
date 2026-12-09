"""Datos de ejemplo para maquetar la interfaz (sin base de datos)."""

NAV_ITEMS = ["Laptops", "Smartphones", "Audio", "Accesorios"]

# Banners secundarios (tarjetas de categoría): cambia "image" por la ruta de
# otra imagen dentro de assets/ (PNG, JPG, WebP o SVG).
CATEGORIES = [
    {"name": "Laptops", "image": "images/cat_laptops.png",
     "colors": ["#DCD2FD", "#F1ECFE"]},
    {"name": "Smartphones", "image": "images/cat_smartphones.png",
     "colors": ["#E4ECFD", "#EBF4FD"]},
    {"name": "Audio", "image": "images/cat_audio.png",
     "colors": ["#E6E6FC", "#EDEFFE"]},
    {"name": "Accesorios", "image": "images/cat_accesorios.png",
     "colors": ["#E5EAFB", "#F4EFFE"]},
]

# Los productos están en frontend/catalogo.py (CATALOGO_PRODUCTOS).

BENEFITS = [
    {"icon": "LOCAL_SHIPPING_OUTLINED", "title": "Envío gratis",
     "subtitle": "En compras desde $999 MXN"},
    {"icon": "VERIFIED_USER_OUTLINED", "title": "Compra segura",
     "subtitle": "Tus datos siempre protegidos"},
    {"icon": "WORKSPACE_PREMIUM_OUTLINED", "title": "Garantía oficial",
     "subtitle": "En todos nuestros productos"},
]
