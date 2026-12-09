"""Sección "Más vendidos" con tarjetas de producto."""

import flet as ft

from frontend import theme as t
from frontend.catalogo import CATALOGO_PRODUCTOS
from frontend.components.common import fake_button, label, product_image

# Tarjetas por fila en "Más vendidos". Con 4 se conserva el tamaño original.
PRODUCTOS_POR_FILA = 4


def _formato_precio(precio):
    """Convierte 16999 en "$16,999 MXN"."""
    return f"${precio:,} MXN"


def _section_title(text):
    return ft.Row(
        [
            ft.Container(width=6, height=32, bgcolor=t.PRIMARY, border_radius=3),
            label(text, 28, t.MONT_BOLD, t.TEXT_PRIMARY),
        ],
        spacing=20,
    )


def _rating(rating, reviews):
    stars = [ft.Icon(ft.Icons.STAR_ROUNDED, color=t.STAR, size=19) for _ in range(5)]
    return ft.Row(
        [*stars, ft.Container(width=6),
         label(f"{rating} ({reviews})", 15, t.NUNITO, t.TEXT_SECONDARY)],
        spacing=0,
        tight=True,
    )


def _product_card(product):
    """Tarjeta de un producto. Los datos vienen de frontend/catalogo.py."""
    info = ft.Column(
        [
            label(product["nombre"], 16, t.NUNITO_XBOLD, t.TEXT_PRIMARY,
                  max_lines=2, style=ft.TextStyle(height=1.2, letter_spacing=-0.2)),
            _rating(product["calificacion"], product["resenas"]),
            ft.Container(height=2),
            label(_formato_precio(product["precio"]), 21, t.MONT_XBOLD, t.PRICE),
            ft.Container(height=4),
            fake_button(
                "Agregar al carrito", font=t.NUNITO_SEMIBOLD, size=15,
                color=t.PRIMARY_DARK, bgcolor=t.LAVENDER_BTN, width=176,
                height=36, radius=6, icon=ft.Icons.SHOPPING_CART_OUTLINED,
                icon_first=True, icon_size=21, spacing=8,
            ),
        ],
        spacing=6,
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
    )
    return ft.Container(
        expand=1,
        height=178,
        bgcolor=t.WHITE,
        border=ft.Border.all(1, t.BORDER),
        border_radius=t.RADIUS_MD,
        shadow=ft.BoxShadow(blur_radius=12, spread_radius=0,
                            color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)),
        padding=ft.Padding.only(left=14, right=14, top=10, bottom=10),
        content=ft.Row(
            [
                ft.Container(
                    width=160,
                    alignment=ft.Alignment.CENTER,
                    # Imagen del producto: se cambia en "imagen" de frontend/catalogo.py
                    content=product_image(product["imagen"], 160, 150),
                ),
                info,
            ],
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def best_sellers():
    destacados = [p for p in CATALOGO_PRODUCTOS if p["destacado"]]
    filas = []
    for inicio in range(0, len(destacados), PRODUCTOS_POR_FILA):
        grupo = destacados[inicio:inicio + PRODUCTOS_POR_FILA]
        tarjetas = [_product_card(p) for p in grupo]
        # Huecos vacíos para que una fila incompleta mantenga el ancho de las tarjetas
        tarjetas += [ft.Container(expand=1)
                     for _ in range(PRODUCTOS_POR_FILA - len(grupo))]
        filas.append(ft.Row(tarjetas, spacing=16))
    return ft.Column(
        [_section_title("Más vendidos"), *filas],
        spacing=14,
    )
