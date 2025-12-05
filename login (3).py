# ...existing code...
import flet as ft

def main(page: ft.Page):
    page.title = "Collapsible Navigation Rail"
    page.window_width = 600
    page.window_height = 800
    page.window_maximizable = False
    page.bgcolor = "#FFFFFF"

    # Estado do menu (expandido ou colapsado)
    is_expanded = True

    # Atualiza o menu lateral conforme estado
    def update_menu():
        sidebar.width = 200 if is_expanded else 70

        # Ajusta alinhamento dos itens conforme estado
        sidebar.content.horizontal_alignment = (
            ft.CrossAxisAlignment.START if is_expanded else ft.CrossAxisAlignment.CENTER
        )

        # Limpa e recria os controles do sidebar
        sidebar.content.controls.clear()

        # Lista de opções: (ícone, texto)
        menu_items = [
            (ft.Icons.HOME, "Home"),
            (ft.Icons.SEARCH, "Search"),
            (ft.Icons.FAVORITE, "Favorites"),
            (ft.Icons.SETTINGS, "Settings"),
        ]

        for icon, text in menu_items:
            # Cada item é um TextButton com ícone sempre visível e texto condicional
            item = ft.TextButton(
                content=ft.Row(
                    controls=[
                        ft.Icon(icon, size=24, color="white"),
                        ft.Text(text, visible=is_expanded, size=16, color="white"),
                    ],
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                style=ft.ButtonStyle(
                    padding=ft.padding.symmetric(vertical=8, horizontal=10),
                    alignment=ft.alignment.center_left,
                ),
                on_click=lambda e, t=text: print(f"Clicked {t}"),
            )
            sidebar.content.controls.append(item)

        # Espaço antes do toggle
        sidebar.content.controls.append(ft.Container(height=10))

        # Botão de toggle no final do menu
        toggle_icon = ft.Icons.ARROW_BACK if is_expanded else ft.Icons.ARROW_FORWARD
        toggle_button = ft.IconButton(
            icon=toggle_icon,
            icon_color="white",
            on_click=toggle_menu,
            tooltip="Expand/Collapse menu",
        )
        sidebar.content.controls.append(
            ft.Container(
                content=toggle_button,
                alignment=ft.alignment.center,
                margin=ft.margin.only(top=10),
            )
        )

        page.update()

    # Função para alternar expandir/colapsar o menu
    def toggle_menu(e):
        nonlocal is_expanded
        is_expanded = not is_expanded
        update_menu()

    # Container do sidebar
    sidebar = ft.Container(
        width=200,
        bgcolor="#6200EE",
        padding=ft.padding.all(10),
        border_radius=ft.border_radius.only(top_right=10, bottom_right=10),
        content=ft.Column(
            controls=[],
            spacing=6,
            horizontal_alignment=ft.CrossAxisAlignment.START,
        ),
    )

    # Conteúdo principal de exemplo
    main_content = ft.Container(
        expand=True,
        bgcolor="#F0F0F0",
        content=ft.Text("Main Content Area", size=24),
        alignment=ft.alignment.center,
    )

    # Adiciona ao layout: sidebar + conteúdo
    page.add(
        ft.Row(
            controls=[
                sidebar,
                main_content,
            ],
            expand=True,
            spacing=0,
        )
    )

    update_menu()


ft.app(target=main)
