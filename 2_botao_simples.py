import flet as ft

def main(page: ft.Page):
    page.title = "Meu Primeiro Botão"
    page.padding = 20

    mensagem = ft.Text(
        value="Clique no botão abaixo!",
        size=20,
        text_align=ft.TextAlign.CENTER
    )

    def botao_clicado(evento):
        mensagem.value = "🎉 Parabéns! Você clicou no botão!"
        mensagem.color = ft.Colors.GREEN
        page.update()

    meu_botao = ft.ElevatedButton(
        text="Clique em mim!",
        on_click=botao_clicado,
        width=200,
        height=50,
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE
    )

    page.add(mensagem)
    page.add(meu_botao)

ft.app(target=main)
