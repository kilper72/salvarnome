from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.storage.jsonstore import JsonStore
from kivy.lang import Builder
import os

store = JsonStore(os.path.join(os.getcwd(), "dados.json"))

class TelaInicial(Screen):
    def salvar_nome(self):
        nome = self.ids.input_nome.text.strip()
        if nome:
            store.put("usuario", nome=nome)
            self.manager.get_screen("boasvindas").ids.lbl_boasvindas.text = f"Bem-vindo, {nome}!"
            self.manager.current = "boasvindas"

class TelaBoasVindas(Screen):
    def on_pre_enter(self):
        if store.exists("usuario"):
            nome = store.get("usuario")["nome"]
            self.ids.lbl_boasvindas.text = f"Bem-vindo, {nome}!"
        else:
            self.ids.lbl_boasvindas.text = "Nenhum nome salvo."

class GerenciadorTelas(ScreenManager):
    pass

class MeuApp(App):
    def build(self):
        Builder.load_file("telas.kv")  
        sm = GerenciadorTelas()
        sm.add_widget(TelaInicial(name="inicial"))
        sm.add_widget(TelaBoasVindas(name="boasvindas"))
        if store.exists("usuario"):
            sm.current = "boasvindas"
        else:
            sm.current = "inicial"
        return sm

if __name__ == "__main__":
    MeuApp().run()