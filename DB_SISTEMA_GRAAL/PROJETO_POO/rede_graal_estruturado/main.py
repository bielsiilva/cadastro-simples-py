from gui.login import TelaLogin
    
import os


# Criação automática das pastas importantes
os.makedirs("notas_fiscais", exist_ok=True)
os.makedirs("assets/icons", exist_ok=True)


if __name__ == "__main__":
    TelaLogin().mainloop()
