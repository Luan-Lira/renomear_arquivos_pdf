import os 
import pandas as pd


#base fornecedores
base_forn = pd.read_excel("todos_fornecedores.xlsx", sheet_name="base_forn_datasul", dtype=str)

#caminho
caminho_pdf = "C:/Users/luan.lira/Python/automacao/manipular_arquivos_pastas/pdfs_NFe"
# arquivos = os.listdir(caminho_pdf)


for pasta_atual, subpastas, arquivos in os.walk(caminho_pdf):
    for arquivo in arquivos:
        cnpj_emitente = arquivo[6:20]
        ano = arquivo[2:4] 
        mes = arquivo[4:6]
        nf = arquivo[25:34]
        modelo_nf = arquivo[20:22]
        mod = {
            "55":"NF",
            "57":"CTe"
        }
        if modelo_nf in mod:
            resultado_modelo = mod[modelo_nf]

        # cnpj_codigo = base_forn.loc[base_forn["CNPJ texto"] == cnpj_emitente, "Código"].values[0]
        dicionario_base_forn = dict(zip(base_forn["CNPJ texto"], base_forn["Código"]))
        codigo = dicionario_base_forn.get(cnpj_emitente, "SEM CODIGO")
        # print(codigo)
        if arquivo.lower().endswith('.pdf') and not arquivo.lower().startswith('forn'):
            if codigo != "SEM CODIGO":
                nome_antigo = os.path.join(pasta_atual, arquivo)
                nome_novo = os.path.join(pasta_atual, f"FORN {codigo} {resultado_modelo} {int(nf)}.pdf")  # - {mes}_{ano}
                if not os.path.exists(nome_novo):
                    os.rename(nome_antigo, nome_novo)
                else:
                    print(f"Arquivo já existe, {nome_novo}")
print("arquivos renomeados.")    