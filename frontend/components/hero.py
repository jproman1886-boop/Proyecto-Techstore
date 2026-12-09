"""Banner principal: "Tecnología que impulsa tu día"."""

import flet as ft

from frontend import theme as t
from frontend.components.common import fade, fake_button, label, product_image

HERO_HEIGHT = 278
HERO_IMAGE_WIDTH = 858  # proporción de images/hero.png a 278 px de alto


def _title():
    title_style = ft.TextStyle(height=1.0)
    gradient_text = ft.ShaderMask(
        blend_mode=ft.BlendMode.SRC_IN,
        shader=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=[t.CYAN, t.GRADIENT_LILAC],
        ),
        content=label("tu día", 50, t.MONT_XBOLD, t.WHITE, style=title_style),
    )
    return ft.Column(
        [
            label("Tecnología que", 50, t.MONT_XBOLD, t.WHITE, style=title_style),
            ft.Row(
                [label("impulsa ", 50, t.MONT_XBOLD, t.WHITE, style=title_style),
                 gradient_text],
                spacing=0,
                tight=True,
            ),
        ],
        spacing=0,
    )


def hero():
    text_block = ft.Container(
        left=85, top=0, bottom=0,
        alignment=ft.Alignment.CENTER_LEFT,
        content=ft.Column(
            [
                _title(),
                ft.Container(height=6),
                ft.Container(
                    width=470,
                    content=label(
                        "Laptops, smartphones, audio y más, con la mejor "
                        "tecnología y envío a todo México.",
                        20, t.NUNITO, ft.Colors.with_opacity(0.92, t.WHITE),
                        style=ft.TextStyle(height=1.2),
                    ),
                ),
                ft.Container(height=10),
                fake_button(
                    "Explorar productos", font=t.NUNITO_BOLD, size=20,
                    color=t.WHITE, bgcolor=t.PRIMARY, width=288, height=48,
                    icon=ft.Icons.ARROW_FORWARD,
                ),
            ],
            spacing=4,
            tight=True,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )

    # Imagen del banner principal: cambia "images/hero.png" por otra ruta dentro
    # de assets/. Si cambia la proporción, ajusta HERO_IMAGE_WIDTH.
    image = ft.Container(
        right=0, top=0, bottom=0,
        content=fade(
            product_image("images/hero.png", HERO_IMAGE_WIDTH, HERO_HEIGHT,
                          fit=ft.BoxFit.COVER),
            left=True, edge=0.10,
        ),
    )

    return ft.Container(
        height=HERO_HEIGHT,
        border_radius=t.RADIUS_LG,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=["#111741", "#141745", "#0F2357"],
        ),
        content=ft.Stack([image, text_block], expand=True),
    )
