import requests
from io import BytesIO
from PIL import Image # Biblioteca Pillow
import matplotlib.pyplot as plt

def desenhar_logo_opera_gx_por_link():
    """
    Baixa o logo do Opera a partir de um link, abre a imagem com Pillow 
    e a exibe usando Matplotlib.
    """
    
    # URL de uma imagem pública do logo oficial do Opera
    LOGO_URL = "https://logosandtypes.com/wp-content/uploads/2021/04/Opera-GX.png"

    print(f"Buscando a imagem do logo em: {LOGO_URL}")
    
    try:
        # 1. Busca a imagem pelo link (requer a biblioteca 'requests')
        response = requests.get(LOGO_URL)
        response.raise_for_status() # Lança uma exceção para códigos de status HTTP ruins (4xx ou 5xx)

        # 2. Usa a biblioteca Pillow (PIL) para abrir a imagem na memória
        # BytesIO trata o conteúdo binário da resposta como um arquivo em memória
        imagem_bytes = BytesIO(response.content)
        img = Image.open(imagem_bytes) 

        print(f"Imagem carregada com sucesso! Formato: {img.format}, Tamanho: {img.size}")

        # 3. Utiliza Matplotlib para exibir a imagem
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Exibe a imagem processada pelo Pillow
        ax.imshow(img)
        
        # Configurações de exibição do Matplotlib
        ax.set_title("Logo do Opera GX", fontsize=16)
        ax.axis('off') # Remove os eixos
        plt.show()

    except requests.exceptions.RequestException as e:
        print(f"\nErro ao buscar o link: Certifique-se de que a URL está correta e a internet está conectada.")
        print(f"Detalhes do erro: {e}")
    except Exception as e:
        print(f"\nErro ao processar ou exibir a imagem com Pillow/Matplotlib.")
        print(f"Detalhes do erro: {e}")

if __name__ == "__main__":
    desenhar_logo_opera_gx_por_link()