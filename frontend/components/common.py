"""Piezas reutilizables. Los "botones" son contenedores: se ven como botones
pero no tienen ninguna acción (solo frontend)."""

import flet as ft


def label(value, size, font, color, **kwargs):
    return ft.Text(value, size=size, font_family=font, color=color, **kwargs)


def fake_button(text, *, font, size, color, bgcolor, width, height,
                radius=8, icon=None, icon_first=False, icon_size=22, spacing=10):
    """Botón solo visual: no tiene on_click."""
    parts = [label(text, size, font, color)]
    if icon:
        ic = ft.Icon(icon, color=color, size=icon_size)
        parts = [ic, *parts] if icon_first else [*parts, ic]
    return ft.Container(
        width=width,
        height=height,
        bgcolor=bgcolor,
        border_radius=radius,
        alignment=ft.Alignment.CENTER,
        content=ft.Row(parts, spacing=spacing, tight=True,
                       alignment=ft.MainAxisAlignment.CENTER),
    )


def product_image(src, width, height, fit=ft.BoxFit.CONTAIN):
    """Imagen con un respaldo neutro si el archivo no carga."""
    return ft.Image(
        src=src,
        width=width,
        height=height,
        fit=fit,
        error_content=ft.Container(
            width=width, height=height, bgcolor="#E5E7EB",
            alignment=ft.Alignment.CENTER,
            content=ft.Icon(ft.Icons.IMAGE_OUTLINED, color="#94A3B8"),
        ),
    )


def fade(control, *, left=False, right=False, edge=0.14):
    """Desvanece los bordes de una imagen para fundirla con el fondo."""
    colors, stops = [], []
    if left:
        colors += [ft.Colors.TRANSPARENT, ft.Colors.WHITE]
        stops += [0.0, edge]
    else:
        colors += [ft.Colors.WHITE]
        stops += [0.0]
    if right:
        colors += [ft.Colors.WHITE, ft.Colors.TRANSPARENT]
        stops += [1.0 - edge, 1.0]
    else:
        colors += [ft.Colors.WHITE]
        stops += [1.0]
    return ft.ShaderMask(
        content=control,
        blend_mode=ft.BlendMode.DST_IN,
        shader=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=colors,
            stops=stops,
        ),
    )
