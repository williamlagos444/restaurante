
import json
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


# -------- PANTALLA INICIAL --------
class InicioScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        layout.add_widget(Label(
            text="Restaurante Sabor y Sazon WL",
            font_size=32
        ))

        btn = Button(text="Ver menú", size_hint=(1, 0.2))
        btn.bind(on_press=self.ir_menu)
        layout.add_widget(btn)

        self.add_widget(layout)

    def ir_menu(self, instance):
        self.manager.current = "categorias"


# -------- PANTALLA DE CATEGORÍAS --------
class CategoriasScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.layout.add_widget(
            Label(text="Categorías", font_size=28)
        )

        categorias = ["Comidas", "Bebidas", "Postres"]

        for cat in categorias:
            btn = Button(text=cat, size_hint=(1, 0.2))
            btn.bind(on_press=self.ver_productos)
            self.layout.add_widget(btn)

        self.add_widget(self.layout)

    def ver_productos(self, instance):
        self.manager.get_screen("productos").categoria = instance.text
        self.manager.current = "productos"


# -------- PANTALLA DE PRODUCTOS --------
class ProductosScreen(Screen):
    categoria = ""

    def on_enter(self):
        self.clear_widgets()

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(
            text=f"Productos - {self.categoria}",
            font_size=26
        ))

        with open("menu.json", "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        for producto in datos["productos"]:
            if producto["categoria"] == self.categoria:
                layout.add_widget(Label(
                    text=f'{producto["nombre"]} - L. {producto["precio"]}',
                    font_size=20
                ))

        btn_volver = Button(text="Volver", size_hint=(1, 0.2))
        btn_volver.bind(on_press=lambda x: self.volver())
        layout.add_widget(btn_volver)

        self.add_widget(layout)

    def volver(self):
        self.manager.current = "categorias"


# -------- APP PRINCIPAL --------
class MenuApp(App):
    def build(self):
        sm = ScreenManager()

        sm.add_widget(InicioScreen(name="inicio"))
        sm.add_widget(CategoriasScreen(name="categorias"))
        sm.add_widget(ProductosScreen(name="productos"))

        sm.current = "inicio"
        return sm


if __name__ == "__main__":
    MenuApp().run()