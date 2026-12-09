"""Catálogo temporal de productos de Tech Store.

Esta lista sustituye temporalmente a una base de datos. Más adelante será
reemplazada por datos obtenidos desde SQLite.

CÓMO MODIFICAR UN PRODUCTO
- nombre, categoria, descripcion: escribe el texto entre comillas.
- precio, precio_anterior: números enteros en pesos MXN, sin "$" ni comas
  (la tarjeta los muestra como "$16,999 MXN").
- precio_anterior, descuento, etiqueta: usa None si el producto no los tiene.
- descuento: porcentaje como número entero (15 significa 15 %).
- destacado: True para mostrarlo en la sección "Más vendidos".
- calificacion, resenas: estrellas y número de reseñas de la tarjeta.

CÓMO CAMBIAR LA IMAGEN DE UN PRODUCTO
- Copia la imagen (SVG, PNG, JPG o WebP) en assets/images/ y escribe aquí su
  ruta relativa a assets/, por ejemplo: "images/mi_producto.png".
- Si el archivo no existe o no carga, la tarjeta muestra un icono de respaldo.
"""

CATALOGO_PRODUCTOS = [
    # --- Productos destacados (se muestran en "Más vendidos") ---
    {
        "id": 1,
        "nombre": "Laptop TechBook 14”",
        "categoria": "Laptops",
        "descripcion": "Laptop ligera de 14 pulgadas para trabajo y estudio.",
        "precio": 16999,
        "precio_anterior": 19999,
        "descuento": 15,
        "etiqueta": "Más vendido",
        "destacado": True,
        "imagen": "images/prod_laptop.png",
        "calificacion": "4.8",
        "resenas": 324,
    },
    {
        "id": 2,
        "nombre": "Smartphone TechPhone 128 GB",
        "categoria": "Smartphones",
        "descripcion": "Smartphone con 128 GB de almacenamiento y cámara triple.",
        "precio": 8499,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        "imagen": "images/prod_phone.png",
        "calificacion": "4.7",
        "resenas": 519,
    },
    {
        "id": 3,
        "nombre": "Audífonos TechSound Pro",
        "categoria": "Audio",
        "descripcion": "Audífonos inalámbricos con cancelación de ruido.",
        "precio": 2799,
        "precio_anterior": 3299,
        "descuento": 15,
        "etiqueta": "Oferta",
        "destacado": True,
        "imagen": "images/prod_headphones.png",
        "calificacion": "4.8",
        "resenas": 287,
    },
    {
        "id": 4,
        "nombre": "Smartwatch TechWatch",
        "categoria": "Accesorios",
        "descripcion": "Reloj inteligente con monitor de actividad y notificaciones.",
        "precio": 1999,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": True,
        "imagen": "images/prod_watch.png",
        "calificacion": "4.7",
        "resenas": 631,
    },
    {
        "id": 5,
        "nombre": "Bocina TechBeat Mini",
        "categoria": "Audio",
        "descripcion": "Bocina Bluetooth portátil resistente al agua.",
        "precio": 1299,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Nuevo",
        "destacado": True,
        "imagen": "images/bocina_techbeat.svg",
        "calificacion": "4.6",
        "resenas": 142,
    },
    # --- Resto del catálogo ---
    {
        "id": 6,
        "nombre": "Laptop TechBook Pro 16”",
        "categoria": "Laptops",
        "descripcion": "Laptop de 16 pulgadas para diseño, programación y juegos.",
        "precio": 27999,
        "precio_anterior": 31999,
        "descuento": 13,
        "etiqueta": "Oferta",
        "destacado": False,
        "imagen": "images/laptop_techbook_pro.svg",
        "calificacion": "4.9",
        "resenas": 98,
    },
    {
        "id": 7,
        "nombre": "Smartphone TechPhone Lite 64 GB",
        "categoria": "Smartphones",
        "descripcion": "Smartphone económico con batería de larga duración.",
        "precio": 4999,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/smartphone_techphone_lite.svg",
        "calificacion": "4.5",
        "resenas": 203,
    },
    {
        "id": 8,
        "nombre": "Audífonos TechBuds inalámbricos",
        "categoria": "Audio",
        "descripcion": "Audífonos in-ear con estuche de carga.",
        "precio": 1499,
        "precio_anterior": 1799,
        "descuento": 17,
        "etiqueta": "Oferta",
        "destacado": False,
        "imagen": "images/audifonos_techbuds.svg",
        "calificacion": "4.6",
        "resenas": 356,
    },
    {
        "id": 9,
        "nombre": "Mouse inalámbrico TechClick",
        "categoria": "Accesorios",
        "descripcion": "Mouse ergonómico inalámbrico con receptor USB.",
        "precio": 499,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": None,
        "destacado": False,
        "imagen": "images/mouse_techclick.svg",
        "calificacion": "4.4",
        "resenas": 178,
    },
    {
        "id": 10,
        "nombre": "Cargador rápido TechCharge 65 W",
        "categoria": "Accesorios",
        "descripcion": "Cargador USB-C de carga rápida para laptop y celular.",
        "precio": 699,
        "precio_anterior": None,
        "descuento": None,
        "etiqueta": "Nuevo",
        "destacado": False,
        "imagen": "images/cargador_techcharge.svg",
        "calificacion": "4.7",
        "resenas": 89,
    },
]
