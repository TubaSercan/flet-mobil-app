# main.py - Flet Mobil Uygulama

import flet as ft

def main(page: ft.Page):
    # Sayfa ayarları
    page.title = "İlk Mobil Uygulamam"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Sayaç değişkeni
    counter = ft.Text("0", size=100, weight=ft.FontWeight.BOLD)
    
    # Buton fonksiyonları
    def increment(e):
        counter.value = str(int(counter.value) + 1)
        page.update()
    
    def decrement(e):
        counter.value = str(int(counter.value) - 1)
        page.update()
    
    def reset(e):
        counter.value = "0"
        page.update()
    
    # Arayüz
    page.add(
        ft.Column(
            [
                ft.Text("🚀 İlk Mobil Uygulamam", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(height=30),
                counter,
                ft.Divider(height=30),
                ft.Row(
                    [
                        ft.ElevatedButton(
                            "➖",
                            on_click=decrement,
                            bgcolor=ft.Colors.RED_400,
                            color=ft.Colors.WHITE,
                            width=80,
                            height=50
                        ),
                        ft.ElevatedButton(
                            "Sıfırla",
                            on_click=reset,
                            bgcolor=ft.Colors.GREY_700,
                            color=ft.Colors.WHITE,
                            width=100,
                            height=50
                        ),
                        ft.ElevatedButton(
                            "➕",
                            on_click=increment,
                            bgcolor=ft.Colors.GREEN_400,
                            color=ft.Colors.WHITE,
                            width=80,
                            height=50
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                ),
                ft.Divider(height=50),
                ft.Text("GitHub Actions ile APK oluşturuldu ✅", size=12, color=ft.Colors.GREY_500),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
        )
    )

# Uygulama başlat
ft.app(target=main)
