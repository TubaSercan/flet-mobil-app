# main.py - Flet Mobil Uygulama (Basit Versiyon)

import flet as ft

def main(page: ft.Page):
    # Sayfa ayarları
    page.title = "Sayaç"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Sayaç
    txt_number = ft.Text(value="0", size=80)
    
    def minus_click(e):
        txt_number.value = str(int(txt_number.value) - 1)
        page.update()

    def plus_click(e):
        txt_number.value = str(int(txt_number.value) + 1)
        page.update()

    page.add(
        ft.Text("🚀 İlk Uygulamam", size=30),
        ft.Row(
            [
                ft.IconButton(ft.Icons.REMOVE, on_click=minus_click, icon_size=40),
                txt_number,
                ft.IconButton(ft.Icons.ADD, on_click=plus_click, icon_size=40),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )

ft.app(main)
