import json
import os
import threading
from datetime import datetime
from controladores.comunicacion import Comunicacion, ErrorComunicacion

INTERVALO_BACKUP_MINUTOS = 10


class HiloBackup(threading.Thread):

    def __init__(self, carpeta_backups):
        super().__init__(daemon=True)
        self.comunicacion = Comunicacion()
        self.carpeta_backups = carpeta_backups
        self.evento_detener = threading.Event()

    def run(self):
        os.makedirs(self.carpeta_backups, exist_ok=True)
        intervalo_segundos = INTERVALO_BACKUP_MINUTOS * 60

        while not self.evento_detener.wait(intervalo_segundos):
            self.generar_respaldo()

    def generar_respaldo(self):
        try:
            productos = self.comunicacion.listar('productos')
            ventas = self.comunicacion.listar('ventas')
            detalles = self.comunicacion.listar('detalles')
        except ErrorComunicacion as error:
            print(f'[Backup] {error} Se intentará en el siguiente ciclo.')
            return
        except Exception as error:
            print(f'[Backup] Error inesperado al consultar: {error}')
            return

        ahora = datetime.now()
        datos_respaldo = {
            'fecha_backup': ahora.strftime('%Y-%m-%d %H:%M:%S'),
            'productos': productos,
            'ventas': ventas,
            'detalles': detalles,
        }

        nombre_archivo = f"backup_{ahora.strftime('%Y%m%d_%H%M%S')}.json"
        ruta = os.path.join(self.carpeta_backups, nombre_archivo)

        try:
            with open(ruta, 'w', encoding='utf-8') as archivo:
                json.dump(datos_respaldo, archivo, indent=4, ensure_ascii=False)
            print(f'[Backup] Copia guardada exitosamente: {nombre_archivo}')
        except OSError as error:
            print(f'[Backup] No se pudo escribir el archivo: {error}')

    def detener(self):
        self.evento_detener.set()
