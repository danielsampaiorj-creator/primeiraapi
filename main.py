import os
import traceback
import unicodedata
import re
from dotenv import load_dotenv
from integrações.automacao_navegador import ConectRh
from core.path import AutomacaoArquivos
from integrações.automacao_excel import FrequenciasDf, RelatorioGeral, CriarPlanilhaFrequencias
from core.data import subtrair_dias_uteis_hoje

load_dotenv()

def main():
    email = os.getenv('EMAIL')
    senha = os.getenv('SENHA')
    CIEDS_CONECT = ConectRh()
    CIEDS_CONECT.abrir_navegador()
    CIEDS_CONECT.logar(email, senha)
    CIEDS_CONECT.pagina_contratos()
    CIEDS_CONECT.baixar_contratos()
    CIEDS_CONECT.fechar_popup()
    arquivo_planilha_contratos = AutomacaoArquivos()
    arquivo_planilha_contratos.buscar_ultimo_arquivo(
        nome_arquivo='Contratos.csv',
        diretorio_busca=r'C:\Users\danielsampaio.rj\Desktop\Documentos\Thomas\planilhas'
        )
    planilha_contratos = RelatorioGeral(
        caminho_db=arquivo_planilha_contratos.caminho_arquivo,
        coluna_nomes='CandidatoNome',
        coluna_curso='CursoAprendizagem',
        coluna_status=None,
        coluna_atraso=None,
        coluna_abono=None
        )
    planilha_contratos.ler_base()
    df_dict = planilha_contratos.converter_para_dict()
    return df_dict

if __name__ == "__main__":
    main()