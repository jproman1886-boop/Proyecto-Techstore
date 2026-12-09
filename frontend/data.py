"""Datos de ejemplo para maquetar la interfaz (sin base de datos)."""

NAV_ITEMS = ["Laptops", "Smartphones", "Audio", "Accesorios"]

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

PRODUCTS = [
    {"name": "Laptop TechBook 14”", "rating": "4.8", "reviews": 324,
     "price": "$16,999 MXN", "image": "images/prod_laptop.png"},
    {"name": "Smartphone TechPhone 128 GB", "rating": "4.7", "reviews": 519,
     "price": "$8,499 MXN", "image": "images/prod_phone.png"},
    {"name": "Audífonos TechSound Pro", "rating": "4.8", "reviews": 287,
     "price": "$2,799 MXN", "image": "images/prod_headphones.png"},
    {"name": "Smartwatch TechWatch", "rating": "4.7", "reviews": 631,
     "price": "$1,999 MXN", "image": "images/prod_watch.png"},
]

BENEFITS = [
    {"icon": "LOCAL_SHIPPING_OUTLINED", "title": "Envío gratis",
     "subtitle": "En compras desde $999 MXN"},
    {"icon": "VERIFIED_USER_OUTLINED", "title": "Compra segura",
     "subtitle": "Tus datos siempre protegidos"},
    {"icon": "WORKSPACE_PREMIUM_OUTLINED", "title": "Garantía oficial",
     "subtitle": "En todos nuestros productos"},
]
