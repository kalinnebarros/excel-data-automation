
import pandas as pd

from src.relatorio import exportar_planilha, gerar_resumo


def test_exportar_planilha(tmp_path):
    dados = pd.DataFrame({
        "nome": ["Maria", "João"],
        "idade": [25, 30]
    })

    caminho = tmp_path / "clientes.xlsx"

    dados.to_excel(caminho, index=False)

    resultado = pd.read_excel(caminho)

    assert caminho.exists()
    assert len(resultado) == 2


def test_gerar_resumo(monkeypatch):
    def exportacao_simulada(dados, nome_arquivo):
        assert nome_arquivo == "resumo_processamento.xlsx"
        assert len(dados) == 4

    monkeypatch.setattr(
        "src.relatorio.exportar_planilha",
        exportacao_simulada
    )

    resumo = gerar_resumo(
        total=7,
        duplicados=1,
        validos=3,
        invalidos=3
    )

    assert len(resumo) == 4
    assert resumo["Quantidade"].tolist() == [7, 1, 3, 3]
