import flet as ft

def main(page: ft.Page):
    page.title = "App de finanças"
    page.window_width = 300
    page.window_height = 480

    texto_boas_vindas = ft.Text(value="Bem vindos ao app de finanças!", size=20)
    page.add(texto_boas_vindas)

ft.app(target=main)