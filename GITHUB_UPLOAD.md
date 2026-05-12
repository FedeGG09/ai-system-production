# Cómo subir este repositorio a GitHub

## 1) Descomprimir el zip

Descargá el archivo `.zip` y descomprimilo en tu máquina.

## 2) Abrir terminal dentro de la carpeta del proyecto

```bash
cd ai-system-production
```

## 3) Inicializar git

```bash
git init
git add .
git commit -m "Initial commit: AI system in production"
```

## 4) Crear el repo en GitHub

Desde GitHub creá un nuevo repositorio vacío, por ejemplo:

`ai-system-production`

## 5) Conectar el remoto

```bash
git remote add origin https://github.com/TU_USUARIO/ai-system-production.git
git branch -M main
git push -u origin main
```

## 6) Si ya existe un remoto y querés actualizar

```bash
git add .
git commit -m "Update repository"
git push
```

## 7) Recomendación

Antes de subir, revisá que:
- `.env` no esté incluido
- las claves reales estén en variables de entorno
- el README describa bien el flujo del proyecto
