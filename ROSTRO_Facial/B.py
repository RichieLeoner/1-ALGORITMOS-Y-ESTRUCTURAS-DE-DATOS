import cv2
import face_recognition

# Ruta a la imagen de referencia (tu rostro)
ruta_imagen_referencia = "mi_rostro.jpg"

# Cargar y codificar la imagen de referencia
imagen_ref = face_recognition.load_image_file(ruta_imagen_referencia)
codificaciones_ref = face_recognition.face_encodings(imagen_ref)

if len(codificaciones_ref) == 0:
    print("No se detectó rostro en la imagen de referencia. Usa una imagen clara con un solo rostro.")
    exit()

codificacion_referencia = codificaciones_ref[0]

# Iniciar cámara web
cap = cv2.VideoCapture(0)

print("Coloca tu rostro frente a la cámara. Presiona 'ESC' para salir.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error al acceder a la cámara")
        break

    frame = cv2.flip(frame, 1)  # Espejar imagen (opcional)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detectar todas las caras en el frame actual
    ubicaciones_rostros = face_recognition.face_locations(rgb_frame)
    codificaciones_rostros = face_recognition.face_encodings(rgb_frame, ubicaciones_rostros)

    for (top, right, bottom, left), codificacion_rostro in zip(ubicaciones_rostros, codificaciones_rostros):
        # Comparar con rostro de referencia
        coincidencias = face_recognition.compare_faces([codificacion_referencia], codificacion_rostro)

        if coincidencias[0]:
            color = (0, 255, 0)  # Verde
            texto = "True"
        else:
            color = (0, 0, 255)  # Rojo
            texto = "False"

        # Dibujar rectángulo y texto
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.rectangle(frame, (left, bottom), (right, bottom + 30), color, -1)
        cv2.putText(frame, texto, (left + 6, bottom + 22), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Reconocimiento Facial", frame)

    # Salir con tecla ESC
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
