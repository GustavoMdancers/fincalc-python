from playwright.sync_api import Page, expect
from pages.navbar_component import NavbarComponent
from pages.login_modal_page import LoginModalPage
from pages.portfolio_page import PortfolioPage


def test_submissao_formulario_login_vazio(
    page: Page,
    base_url: str,
    navbar: NavbarComponent,
    login_modal: LoginModalPage,
):
    page.goto(base_url)
    navbar.clicar_entrar()
    expect(login_modal.container_modal).to_be_visible()
    login_modal.submeter()
    expect(login_modal.mensagem_erro).to_be_visible(timeout=5000)


def test_aporte_negativo_bloqueado_na_carteira(
    logged_page: Page,
    navbar: NavbarComponent,
    portfolio_page: PortfolioPage,
):
    navbar.navegar_para_carteira()
    portfolio_page.cadastrar_aporte(
        ativo="Poupança",
        quantidade="-200.00",
        preco="1.00",
        dias_inv="30",
        dias_plan="180",
    )
    expect(portfolio_page.alerta_erro).to_be_visible(timeout=5000)


def test_input_desabilitado_e_acessibilidade_basica(
    logged_page: Page,
    navbar: NavbarComponent,
    portfolio_page: PortfolioPage,
):
    navbar.navegar_para_carteira()
    expect(portfolio_page.campo_desabilitado).to_be_disabled()

    imagens_sem_alt = portfolio_page.obter_imagens_sem_alt()
    assert len(imagens_sem_alt) == 0
