import os


#caminho
caminho_pdf = "C:/Users/luan.lira/Python/automacao/manipular_arquivos_pastas/pdfs_NFe"



for pasta_atual, subpastas, arquivos in os.walk(caminho_pdf):
    for arquivo in arquivos:
        if arquivo.lower().endswith('.pdf') and arquivo.lower().startswith('forn'):
            caminho_arquivo = os.path.join(pasta_atual, arquivo)
            try:
                if os.path.exists(caminho_arquivo):
                    os.remove(caminho_arquivo)      
            except OSError as e:
                print(f"Erro: {e.filename} - {e.strerror}.")     
print("arquivos removidos.")    

