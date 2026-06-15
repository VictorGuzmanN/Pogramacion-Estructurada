# 1. Ir a la carpeta de tu proyecto
cd "C:\Users\Victor\Documents\IntroduccionProgramacion"

# 2. Inicializar Git (solo si no está inicializado)
git init

# 3. Configurar tu usuario de Git (solo la primera vez)
git config --global user.name "Victor Guzman"
git config --global user.email "tu_correo@ejemplo.com"

# 4. Conectar tu repositorio remoto (solo la primera vez)
git remote add origin https://github.com/VictorGuzmanN/Introducci-n-a-la-Programaci-n-Estructurada-y-Estructuras-de-Control.git

# 5. Agregar todos los archivos
git add .

# 6. Crear un commit con mensaje
git commit -m "Subiendo archivos iniciales"

# 7. Subir a la rama principal (main)
git push origin main
