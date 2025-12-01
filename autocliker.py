import pyautogui
import keyboard
import time

time.sleep(3)  # tempo para mudar de janela antes de começar

while True:  
    pyautogui.click()  # clique
    time.sleep(0.2)  # intervalo entre cliques (segundos)
    if keyboard.is_pressed('esc'):
        break

print('Operação encerrada.\n\nObrigado por usar')
        