from phbot import *
import QtBind
import time

pName = 'AutoZerk'
pVersion = '1.3'

# Saat listesi (Buraya dilediğin saatleri ekleyebilirsin)
ZERK_TIMES = ['07:59:50', '15:59:50', '20:33:10']
lastZerk = ''

# Arayüz oluşturma
gui = QtBind.init(__name__, pName)
QtBind.createLabel(gui, "Status: Active", 10, 10)

def event_loop():
    global lastZerk
    # Bilgisayar saatini al
    current = time.strftime("%H:%M:%S")
    
    if current in ZERK_TIMES:
        if lastZerk != current:
            # Zerk basma komutu
            use_berserker()
            log('Zerk used at: ' + current)
            lastZerk = current

log('Plugin loaded successfully')
