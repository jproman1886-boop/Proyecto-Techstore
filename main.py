# Punto de entrada de Tech Store
from pathlib import Path

import flet as ft

from frontend import theme
from frontend.home_view import build_home

ASSETS_DIR = Path(__file__).parent / "assets"


def main(page: ft.Page):
    page.title = "TechStore"
    page.fonts = theme.FONTS
    page.theme = ft.Theme(font_family=theme.NUNITO)
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = theme.PAGE_BG
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.window.width = 1600
    page.window.height = 1000
    page.add(build_home())


if __name__ == "__main__":
    ft.run(main, assets_dir=str(ASSETS_DIR))
