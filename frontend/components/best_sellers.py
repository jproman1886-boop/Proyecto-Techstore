"""Sección "Más vendidos" con tarjetas de producto."""

import flet as ft

from frontend import theme as t
from frontend.components.common import fake_button, label, product_image
from frontend.data import PRODUCTS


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
    info = ft.Column(
        [
            label(product["name"], 16, t.NUNITO_XBOLD, t.TEXT_PRIMARY,
                  max_lines=2, style=ft.TextStyle(height=1.2, letter_spacing=-0.2)),
            _rating(product["rating"], product["reviews"]),
            ft.Container(height=2),
            label(product["price"], 21, t.MONT_XBOLD, t.PRICE),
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
                    content=product_image(product["image"], 160, 150),
                ),
                info,
            ],
            spacing=14,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def best_sellers():
    return ft.Column(
        [
            _section_title("Más vendidos"),
            ft.Row([_product_card(p) for p in PRODUCTS], spacing=16),
        ],
        spacing=14,
    )
