import cv2

# Cargar la imagen
img = cv2.imread('cara.jpg')

# Redimensionar la imagen (por ejemplo, reducir al 50%)
img_pequena = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)

# Convertir a escala de grises
gray_img = cv2.cvtColor(img_pequena, cv2.COLOR_BGR2GRAY)

# Mostrar la imagen en blanco y negro redimensionada
cv2.imshow('Imagen en Blanco y Negro (Pequeña)', gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Guardar la imagen en blanco y negro redimensionada
cv2.imwrite('imagen_gris_pequena.jpg', gray_img)
