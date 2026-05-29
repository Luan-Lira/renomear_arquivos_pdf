import os 
import pandas as pd


#base fornecedores
base_forn = pd.read_excel("todos_fornecedores.xlsx", sheet_name="base_forn_datasul",dtype=str)

#caminho
caminho_pdf = "C:/Users/luan.lira/Python/automacao/manipular_arquivos_pastas/pdfs_servico"
# arquivos = os.listdir(caminho_pdf)
# print(arquivos)



for pasta_atual, subpastas, arquivos in os.walk(caminho_pdf):
    for arquivo in arquivos:
        cnpj_emitente = arquivo[-18:-4]
        nfs = arquivo[11:-19]
        # cnpj_codigo = base_forn.loc[base_forn["CNPJ texto"] == cnpj_emitente, "Código"].values[0]
        mapa = dict(zip(base_forn["CNPJ texto"], base_forn["Código"]))
        codigo = mapa.get(cnpj_emitente, "SEM_CODIGO")
        # print(codigo)
        if arquivo.lower().endswith('.pdf') and not arquivo.lower().startswith('forn'):
            if codigo != "SEM_CODIGO":   
                nome_antigo = os.path.join(pasta_atual, arquivo)
                nome_novo = os.path.join(pasta_atual, f"FORN {codigo} NFS {int(nfs)}.pdf")
                if not os.path.exists(nome_novo):
                    os.rename(nome_antigo, nome_novo)
                else:
                    print(f"Arquivo já existe, {nome_novo}")
print("arquivos renomeados.")    
