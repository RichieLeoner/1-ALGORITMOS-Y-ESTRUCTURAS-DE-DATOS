import cv2
import face_recognition

# Ruta a tu imagen de referencia (tu rostro)
ruta_imagen = "mi_rostro.jpg"  # Cambia por la ruta correcta de tu imagen

# Cargar imagen y obtener codificación del rostro
imagen_referencia = face_recognition.load_image_file(ruta_imagen)
codificaciones_referencia = face_recognition.face_encodings(imagen_referencia)

if len(codificaciones_referencia) == 0:
    print("No se encontró rostro en la imagen de referencia. Usa una imagen clara con un solo rostro.")
    exit()

codificacion_referencia = codificaciones_referencia[0]

# Inicializar cámara web
cap = cv2.VideoCapture(0)

print("Enfoca tu rostro en la cámara para verificar... Presiona 'q' para salir.")

resultado = False

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error al acceder a la cámara.")
        break

    # Convertir la imagen de BGR (OpenCV) a RGB (face_recognition)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detectar rostros y obtener codificaciones
    rostros_frame = face_recognition.face_encodings(rgb_frame)

    for codificacion_rostro in rostros_frame:
        # Comparar la codificación capturada con la referencia
        coincidencias = face_recognition.compare_faces([codificacion_referencia], codificacion_rostro)

        if coincidencias[0]:
            resultado = True
            print("Rostro reconocido: True")
        else:
            resultado = False
            print("Rostro no reconocido: False")

    # Mostrar el video (opcional, para guiarnos)
    cv2.imshow("Verificación de Rostro", frame)

    # Salir con la tecla 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("Resultado final:", resultado)
