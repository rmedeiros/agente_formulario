# 🚀 Guía Rápida de Inicio

## Pasos para Ejecutar el Agente

### 1. Configurar Variables de Entorno

Crea un archivo `.env` en este directorio:

```bash
OPENAI_API_KEY=tu_clave_api_aqui
```

### 2. Ejecutar el Agente

```bash
uv run python main.py
```

### 3. Proporcionar la Información

Cuando se te solicite, proporciona:
- **URL del formulario**: La dirección web del formulario que quieres rellenar
- **Ruta al JSON**: Por ejemplo `datos_formulario.json`

## 📝 Ejemplo de Datos JSON

El archivo `datos_formulario.json` ya contiene datos de ejemplo:

```json
{
  "nombre": "Juan Pérez",
  "email": "juan.perez@example.com",
  "telefono": "+34 600 123 456",
  "edad": "30",
  "mensaje": "Este es un mensaje de prueba para el formulario",
  "ciudad": "Madrid",
  "pais": "España"
}
```

Puedes crear tus propios archivos JSON con diferentes datos.

## 🔍 ¿Cómo Funciona?

1. **El agente lee el JSON** que le proporcionas
2. **Navega a la URL** del formulario usando Playwright
3. **Mapea automáticamente** los campos del JSON a los campos del formulario
4. **Rellena el formulario** usando las herramientas MCP de Playwright
5. **Te informa del resultado**

## 🎯 Formularios de Prueba

Puedes probar con formularios públicos como:
- Formularios de contacto simples
- Formularios de registro
- Formularios de feedback

⚠️ **Importante**: Usa solo en sitios donde tengas permiso.

## ⚙️ Arquitectura Técnica

```
OpenAI Agent (GPT-4)
    ↓
MCP Server (Playwright)
    ↓
Browser Automation
    ↓
Formulario Web
```

**Sin tools personalizados**: El agente usa directamente las herramientas que expone el servidor MCP de Playwright a través del protocolo estándar MCP.

## 🛠️ Dependencias Principales

- `openai-agents`: Framework de agentes
- `mcp`: Protocolo de contexto de modelo
- Playwright (via npx): Para automatización del navegador

Todo está ya instalado con `uv sync`.
