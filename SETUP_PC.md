# BARU — Guía Rápida de Migración a Nueva PC

Checklist paso a paso para levantar el proyecto BARU desde cero en otra computadora (Windows).

---

## 1. Clonar el Repositorio y Aislar Git (`anderking`)

```powershell
git clone https://github.com/anderking/baru-social.git
cd baru-social
git config --local credential.useHttpPath true
git config --local credential.username anderking
```

Al hacer el primer `git push`, Windows abrirá la ventana de GitHub para iniciar sesión con **`anderking`** únicamente para este repositorio (sin afectar credenciales globales de empresa o Azure DevOps).

---

## 2. Restaurar Archivos Excluidos por `.gitignore`

GitHub **no** guarda videos crudos ni renders pesados (`.mp4`, `.mp3`, `.wav` en `media-entrada/`, `videos-brutos/`, `videos-editados/` y `videos-hyperframes/*/assets/`).

- **Si usas el mismo OneDrive:** espera a que sincronice la carpeta `Baru` completa.
- **Si no usas OneDrive:** copia manualmente `media-entrada/` y `videos-editados/` desde tu respaldo (Drive o USB).

---

## 3. Instalar Dependencias del Sistema

### A. Para piezas publicitarias (`diseno-publicidad-baru`)
- **Google Chrome** (o **Microsoft Edge**, incluido en Windows).
- **FFmpeg** y **FFprobe** accesibles en el `PATH`.

### B. Para Reels y Video (`Hyperframes`)
- **Node.js** (en este equipo: `v24.22.1`).
- **Python 3.12+** con los paquetes usados por `scripts/`:
  ```powershell
  pip install faster-whisper edge-tts
  ```
- **Skills globales de video (`%USERPROFILE%\.agents\skills\`):**
  Copiar desde la PC anterior (o reinstalar) las carpetas de `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `style-sampling`, `slideshow` en `%USERPROFILE%\.agents\skills\`, o ejecutar `hyperframes` una vez para descargar su caché de `chrome-headless-shell`.

---

## 4. Ajustes si Cambia la Ruta o Cuenta

1. **Usuario de Windows distinto a `ander`:** actualizar en `AGENTS.md` (sección 7) la ruta `C:\Users\ander\.agents\skills\...` y la ruta de salida `-o "...\videos-editados\<nombre>.mp4"` al nuevo directorio del proyecto.
2. **Antigravity / Plugins:**
   - Abrir la carpeta del proyecto en Antigravity (cargará `AGENTS.md`, `GEMINI.md` y `.agents/skills/diseno-publicidad-baru/` automáticamente).
   - Reconectar el MCP de **Metricool** en Plugins/MCP para la cuenta `baru.sweet`.

---

## 5. Verificación Rápida

```powershell
git status
python -c "import faster_whisper, edge_tts; print('Python OK')"
ffmpeg -version | Select-Object -First 1
node --version
```
