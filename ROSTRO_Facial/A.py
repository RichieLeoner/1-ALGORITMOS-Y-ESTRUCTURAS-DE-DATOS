import cv2
# import face_recognition

def detectar_rostros(imagen_path, color_rect, texto):
    img = cv2.imread(imagen_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), color_rect, 2)
        cv2.putText(img, texto, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.9, color_rect, 2, cv2.LINE_AA)

    # Redimensionar para mostrar
    img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
    return img

# Cargar clasificador
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Rutas a las imágenes
imagen_true = 'mi_rostro.jpg'       # Tu imagen
imagen_false = 'otra_imagen.jpg'    # Otra imagen diferente

# Procesar imágenes
img_true = detectar_rostros(imagen_true, (0, 255, 0), "True")   # Verde y "True"
img_false = detectar_rostros(imagen_false, (0, 0, 255), "False") # Rojo y "False"

# Mostrar las dos imágenes en ventanas separadas
cv2.imshow('Imagen True', img_true)
cv2.imshow('Imagen False', img_false)

cv2.waitKey(0)
cv2.destroyAllWindows()
