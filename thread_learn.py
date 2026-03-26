import threading
import time

def operario_da_fabrica(id_operario, tempo_de_trabalho):
    """Esta função será executada em uma thread separada."""
    print(f"[Operário {id_operario}] Começando a trabalhar...")
    
    # O sleep simula uma operação lenta (ex: ler um sensor, baixar um arquivo)
    time.sleep(tempo_de_trabalho) 
    
    print(f"[Operário {id_operario}] Terminei o trabalho!")

# ==========================================
# FLUXO PRINCIPAL (Main Thread)
# ==========================================
print("[Main] Abrindo a fábrica...")

# 1. Contratamos o operário (Criamos a Thread), mas ele ainda não começa a trabalhar.
# 'target' é a função que ele vai executar. 'args' são os parâmetros da função (deve ser uma tupla).
minha_primeira_thread = threading.Thread(target=operario_da_fabrica, args=(1, 10))

# 2. Mandamos o operário começar
minha_primeira_thread.start()

# 3. O que a Main Thread faz agora?
print("[Main] O operário está trabalhando, mas eu (Main) estou livre!")
print("[Main] Fechando as portas da fábrica (Fim do script principal).")