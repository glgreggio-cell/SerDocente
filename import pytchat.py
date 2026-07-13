import pytchat
import pandas as pd
import time

VIDEO_ID = "B9UUFgHhH1g" 

def coletar_comentarios(video_id):
    lista_mensagens = []
    try:
        chat = pytchat.create(video_id=video_id)
        print(f"Conectado à live {video_id}! Coletando mensagens...")
        print("Pressione Ctrl+C a qualquer momento para parar e salvar o arquivo.\n")
        
        lista_mensagens = []
        
        while chat.is_alive():
            for c in chat.get().sync_items():
                dados_mensagem = {
                    "DataHora": c.datetime,
                    "Autor": c.author.name,
                    "Mensagem": c.message,
                    "Tipo_Usuario": c.author.type,
                    "Valor_Superchat": c.amountString
                }
                
                lista_mensagens.append(dados_mensagem)
                
                print(f"[{c.datetime}] {c.author.name}: {c.message}")
            
    
            time.sleep(2) 
            
    except KeyboardInterrupt:
        print("\nColeta interrompida manualmente")
        
    finally:
        if lista_mensagens:
            print("\nSalvando dados")
            
            df = pd.DataFrame(lista_mensagens)
            
                      nome_arquivo = f"comentarios_live_{video_id}.csv"
            df.to_csv(nome_arquivo, index=False, encoding='utf-8-sig')
            
            print(f"Sucesso! {len(lista_mensagens)} mensagens foram salvas no arquivo '{nome_arquivo}'.")
        else:
            print("Nenhuma mensagem foi coletada.")

if __name__ == "__main__":
    coletar_comentarios(VIDEO_ID)
