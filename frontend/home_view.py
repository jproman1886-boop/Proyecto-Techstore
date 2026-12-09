"""Pantalla de inicio de Tech Store: une todas las secciones."""

import flet as ft

from frontend import theme as t
from frontend.components.best_sellers import best_sellers
from frontend.components.categories import categories
from frontend.components.header import announcement_bar, header
from frontend.components.hero import hero
from frontend.components.offers import benefits_bar, offers_banner


def build_home():
    body = ft.Container(
        padding=ft.Padding.only(left=t.PAGE_PADDING_X, right=t.PAGE_PADDING_X,
                                top=12, bottom=20),
        content=ft.Column(
            [hero(), categories(), best_sellers(),
             offers_banner(), benefits_bar()],
            spacing=t.SECTION_SPACING,
        ),
    )
    return ft.Column([announcement_bar(), header(), body], spacing=0)
