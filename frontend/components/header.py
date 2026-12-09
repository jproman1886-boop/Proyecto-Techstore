"""Barra de anuncio superior y cabecera (logo, buscador, cuenta, carrito y menú)."""

import flet as ft

from frontend import theme as t
from frontend.components.common import label
from frontend.data import NAV_ITEMS


def announcement_bar():
    text = ft.Text(
        spans=[
            ft.TextSpan("Envío gratis en compras desde ",
                        ft.TextStyle(font_family=t.NUNITO_SEMIBOLD)),
            ft.TextSpan("$999 MXN", ft.TextStyle(font_family=t.NUNITO_XBOLD)),
            ft.TextSpan(" en todo México",
                        ft.TextStyle(font_family=t.NUNITO_SEMIBOLD)),
        ],
        size=17,
        color=t.WHITE,
    )
    return ft.Container(
        height=36,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=["#7631FB", "#6A33FB", "#7D30FB"],
        ),
        alignment=ft.Alignment.CENTER,
        content=ft.Row(
            [ft.Icon(ft.Icons.LOCAL_SHIPPING_OUTLINED, color=t.WHITE, size=24), text],
            spacing=12,
            tight=True,
        ),
    )


def _logo():
    return ft.Row(
        [
            # Logotipo: cambia src por la ruta de otra imagen dentro de assets/
            ft.Image(src="images/logo_t.png", width=48, height=44,
                     fit=ft.BoxFit.CONTAIN),
            label("TechStore", 37, t.MONT_BOLD, t.WHITE),  # nombre de la tienda
        ],
        spacing=10,
        tight=True,
    )


def _search_bar():
    return ft.Container(
        width=692,
        height=44,
        bgcolor=t.WHITE,
        border_radius=10,
        padding=ft.Padding.only(left=18, right=4),
        content=ft.Row(
            [
                ft.Icon(ft.Icons.SEARCH, color=t.TEXT_SECONDARY, size=24),
                label("Buscar productos, marcas y más", 17, t.NUNITO,
                      t.TEXT_MUTED, expand=True),
                ft.Container(
                    width=56,
                    height=36,
                    bgcolor=t.PRIMARY,
                    border_radius=8,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.SEARCH, color=t.WHITE, size=24),
                ),
            ],
            spacing=14,
        ),
    )


def _cart():
    return ft.Stack(
        width=56,
        height=46,
        controls=[
            ft.Container(
                left=0, bottom=0,
                content=ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED,
                                color=t.WHITE, size=36),
            ),
            ft.Container(
                right=0, top=0,
                width=22, height=22,
                bgcolor=t.PRIMARY,
                shape=ft.BoxShape.CIRCLE,
                alignment=ft.Alignment.CENTER,
                content=label("3", 13, t.NUNITO_BOLD, t.WHITE),
            ),
        ],
    )


def _account_and_cart():
    return ft.Row(
        [
            ft.Icon(ft.Icons.PERSON_OUTLINE, color=t.WHITE, size=32),
            label("Mi cuenta", 18, t.NUNITO_SEMIBOLD, t.WHITE),
            ft.Container(width=34),
            ft.Container(width=1, height=36, bgcolor=ft.Colors.with_opacity(0.25, t.WHITE)),
            ft.Container(width=34),
            _cart(),
        ],
        spacing=8,
        tight=True,
    )


def _nav_item(text, highlighted=False):
    if highlighted:
        return label(text, 17, t.NUNITO_XBOLD, t.CYAN)
    return ft.Row(
        [
            label(text, 17, t.NUNITO_SEMIBOLD, t.WHITE),
            ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=t.WHITE, size=22),
        ],
        spacing=4,
        tight=True,
    )


def header():
    top_row = ft.Container(
        height=72,
        content=ft.Row(
            [_logo(), _search_bar(), _account_and_cart()],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
    nav_row = ft.Container(
        height=46,
        content=ft.Row(
            [*[_nav_item(n) for n in NAV_ITEMS], _nav_item("Ofertas", True)],
            spacing=80,
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
    return ft.Container(
        bgcolor=t.NAVY,
        padding=ft.Padding.symmetric(horizontal=76),
        content=ft.Column(
            [top_row, ft.Container(height=1, bgcolor=t.NAV_DIVIDER), nav_row],
            spacing=0,
        ),
    )
