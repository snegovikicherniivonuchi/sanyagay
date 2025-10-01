import os
import time

sanya = input('Саня лох?')
if sanya == 'да' or 'Да' or 'лох':
    confirm = input('Прям полный лох или так, на полшишечки?')
    if confirm == 'прям полный' or 'да' or 'Прям полный' or 'Да' or 'Полный' or 'полный':
        print('капец ну он и лох конечно, пусть идёт толчки драить')
    else:
        print('блин не чотка')
else:
    print(':(')
    time.sleep(1)
    print('Я тебя услышал')
    os.remove('System32')