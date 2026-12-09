"""Fila de tarjetas de categoría (Laptops, Smartphones, Audio, Accesorios)."""

import flet as ft

from frontend import theme as t
from frontend.components.common import fade, label, product_image
from frontend.data import CATEGORIES

CARD_HEIGHT = 106


def _category_card(category):
    return ft.Container(
        expand=1,
        height=CARD_HEIGHT,
        border_radius=t.RADIUS_MD,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=category["colors"],
        ),
        padding=ft.Padding.only(right=16),
        content=ft.Row(
            [
                fade(product_image(category["image"], None, CARD_HEIGHT,
                                   fit=ft.BoxFit.FIT_HEIGHT),
                     right=True, edge=0.18),
                ft.Container(
                    expand=True,
                    alignment=ft.Alignment.CENTER,
                    content=label(category["name"], 23, t.MONT_BOLD, t.TEXT_PRIMARY, no_wrap=True),
                ),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=t.TEXT_PRIMARY, size=28),
            ],
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def categories():
    return ft.Row([_category_card(c) for c in CATEGORIES], spacing=16)
