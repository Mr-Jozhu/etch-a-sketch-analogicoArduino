from PySide6.QtWidgets import QApplication, QWidget

#Importación necesaria solo para acceder desde una CLI 
import sys

#Según la documentación crea una instancia de estas por aplicación
app = QApplication(sys.argv)

# Este widget es el que nos permite darle vida a la app (ventana)
window = QWidget()
window.show() #Fundamental! Ya que las ventanas están ocultas por defecto.

# Iniciamos el ciclo de ejecución
app.exec()

