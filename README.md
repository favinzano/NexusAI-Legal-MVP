# NexusAI Legal Copilot MVP — Fase A UI

Implementación de **Fase A** inspirada en copilot legal (Legora/Harvey style), preservando funcionalidades del MVP original.

## ✅ Checklist visual de Fase A

- [x] **Panel 1 (Sidebar):** Matters / Documentos (carga + indexación + inventario indexado)
- [x] **Panel 2 (Central):** flujo tipo chat/análisis con consulta jurídica y respuestas con fuentes
- [x] **Panel 3 (Derecho):** visor PDF + fuentes de la última respuesta
- [x] Conservado: indexación por página (Chroma)
- [x] Conservado: botón **Ver contexto (Pág. X)** con salto al visor
- [x] Conservado: modo foco / documento completo
- [x] Conservado: memorándum de hallazgos + exportación Excel
- [x] Conservado: análisis de narrativa I-589 con exportación TXT/PDF
- [x] **System prompt bloqueado en backend** (solo lectura en UI)
- [x] Estética clara premium (contraste limpio, tarjetas, controles uniformes)

## Qué cambió (alto nivel)

- Reorganización de UI a arquitectura de 3 paneles:
  - `sidebar`: workspace documental del caso
  - `panel central`: experiencia Copilot para análisis y guardado de hallazgos
  - `panel derecho`: visor/fuentes para validación rápida
- Se añadió listado de documentos ya indexados desde Chroma (metadatos por `source`).
- El prompt de análisis se mantiene fijo en backend (`SYSTEM_ANALYSIS_PROMPT`), sin entrada editable.

## Estructura

- `app.py`
- `requirements.txt`
- `healthcheck.py`
- `run.sh`
- `Dockerfile`
- `docker-compose.yml`

## Ejecución rápida

```bash
cd /home/ubuntu/.openclaw/workspace/nexus-workforce/projects/nexus/nexus-legal-ai-mvp
./run.sh
```

## Servicio persistente (EC2)

```bash
systemctl --user status nexus-streamlit.service
systemctl --user restart nexus-streamlit.service
```

## Validación técnica

```bash
python3 -m py_compile app.py
```

## Calibración CSV (sidebar)

Columnas mínimas:
- `pagina`
- `score_humano`

Opcional:
- `usable_base` (1/0)
