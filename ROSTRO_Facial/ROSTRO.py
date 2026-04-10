import face_recognition
import cv2
import os

# Cargar clasificador preentrenado para rostros
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Imagen (también puede usar cv2.VideoCapture para video)
img = cv2.imread('mi_rostro.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detectar rostros
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

# Dibujar rectángulo alrededor de cada rostro
for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
# Redimensionar imagen antes de mostrar (50%)
img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)

# Mostrar resultado
cv2.imshow('Rostros Detectados', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
