"""Banner "Ofertas de la semana" y barra de beneficios."""

import flet as ft

from frontend import theme as t
from frontend.components.common import fake_button, label
from frontend.data import BENEFITS


def offers_banner():
    return ft.Container(
        height=68,
        border_radius=t.RADIUS_MD,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=["#081A41", "#0D1A4C", "#2A1B78", "#5B2BD0", "#1C297D", "#06204A"],
            stops=[0.0, 0.45, 0.62, 0.76, 0.88, 1.0],
        ),
        padding=ft.Padding.only(left=66, right=50),
        content=ft.Row(
            [
                # Icono del banner de ofertas. Para usar una imagen, sustitúyelo por
                # ft.Image(src="images/mi_imagen.png", width=46, height=46)
                ft.Icon(ft.Icons.LOCAL_OFFER_OUTLINED, color=t.CYAN, size=46),
                ft.Container(width=8),
                label("Ofertas de la semana", 32, t.MONT_XBOLD, t.WHITE),
                ft.Container(width=26),
                ft.Container(width=1, height=36,
                             bgcolor=ft.Colors.with_opacity(0.4, t.WHITE)),
                ft.Container(width=26),
                label("Tecnología top con precios especiales por tiempo limitado.",
                      19, t.NUNITO, t.WHITE),
                ft.Container(expand=True),
                fake_button(
                    "Ver ofertas", font=t.NUNITO_XBOLD, size=19, color=t.NAVY,
                    bgcolor=t.CYAN, width=190, height=42, radius=6,
                    icon=ft.Icons.ARROW_FORWARD,
                ),
            ],
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def _benefit(item):
    return ft.Container(
        expand=1,
        alignment=ft.Alignment.CENTER,
        content=ft.Row(
            [
                ft.Icon(getattr(ft.Icons, item["icon"]), color=t.PRIMARY, size=44),
                ft.Column(
                    [
                        label(item["title"], 19, t.NUNITO_XBOLD, t.TEXT_PRIMARY),
                        label(item["subtitle"], 16, t.NUNITO, t.TEXT_SECONDARY),
                    ],
                    spacing=0,
                    tight=True,
                ),
            ],
            spacing=22,
            tight=True,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


def benefits_bar():
    divider = ft.Container(width=1, height=36, bgcolor=t.DIVIDER)
    items = []
    for i, benefit in enumerate(BENEFITS):
        if i:
            items.append(divider)
        items.append(_benefit(benefit))
    return ft.Container(
        height=68,
        bgcolor=t.LAVENDER_SOFT,
        border_radius=t.RADIUS_MD,
        content=ft.Row(items, spacing=0,
                       vertical_alignment=ft.CrossAxisAlignment.CENTER),
    )
