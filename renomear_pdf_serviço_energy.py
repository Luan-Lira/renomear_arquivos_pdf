import os 

caminho_pdf = "C:/Users/luan.lira/Python/automacao/manipular_arquivos_pastas/pdfs_serv_energy"
arquivos = os.listdir(caminho_pdf)
# print(arquivos)



# #renomear um arquivo - metodo 1
# numero_arquivos = len(arquivos) 
# contador = 0
# print(contador)
# while contador <=numero_arquivos:
#     nome_antigo = os.path.join(caminho_pdf, arquivos[contador])
#     novo_nome = os.path.join(caminho_pdf, f"NF {arquivos[contador]}")

#     os.rename(nome_antigo, novo_nome)
#     print(novo_nome)
#     contador += 1


#metodo 2
for arquivo in arquivos:
    if arquivo.lower().endswith('.pdf') and not arquivo.lower().startswith('forn'):       
        nome_antigo = os.path.join(caminho_pdf, arquivo)
        novo_nome = os.path.join(caminho_pdf, f"FORN 289623 NFS {arquivo}.pdf")
        os.rename(nome_antigo, novo_nome)
print("arquivos renomeados.")        



