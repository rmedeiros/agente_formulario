# Agente de Relleno de Formularios

Agente inteligente que utiliza **OpenAI Agents** con integración **MCP (Model Context Protocol)** y **Playwright** para rellenar automáticamente formularios web a partir de datos JSON.

## 🚀 Características

- **OpenAI Agents**: Utiliza el framework openai-agents para orquestar el comportamiento del agente
- **MCP Playwright**: Integración con Playwright a través del Model Context Protocol para automatización del navegador
- **Entrada flexible**: Acepta cualquier URL de formulario y archivo JSON con los datos
- **Sin tools personalizados**: El agente utiliza directamente las herramientas MCP de Playwright, sin necesidad de implementar tools adicionales
- **Mapeo inteligente**: El agente LLM mapea automáticamente los campos JSON a los campos del formulario

## 📋 Requisitos Previos

- Python 3.11 o superior
- Node.js y npm/npx (para el servidor MCP de Playwright)
- Una cuenta de OpenAI con acceso a la API

## 🔧 Instalación

1. **Clonar o navegar al directorio del proyecto:**

```bash
cd Dia3/agente_formulario
```

2. **Instalar dependencias con uv:**

```bash
uv sync
```

Las dependencias principales son:
- `openai-agents`: Framework de agentes de OpenAI
- `mcp`: Protocolo de Contexto de Modelo
- `playwright-mcp-server`: Servidor MCP para Playwright
- `python-dotenv`: Gestión de variables de entorno

3. **Configurar variables de entorno:**

Crea un archivo `.env` en el directorio del proyecto:

```bash
cp .env.example .env
```

Edita el archivo `.env` y añade tu clave de API de OpenAI:

```
OPENAI_API_KEY=tu_clave_api_de_openai
```

## 📝 Preparar los Datos

El agente necesita un archivo JSON con los datos del formulario. El formato es flexible - el agente intentará mapear las claves del JSON a los campos del formulario.

Ejemplo (`datos_formulario.json`):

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

Puedes crear tus propios archivos JSON con los campos que necesites.

## 🎯 Uso

### Ejecución Básica

```bash
uv run python main.py
```

El agente te pedirá:

1. **URL del formulario**: La dirección web del formulario que deseas rellenar
2. **Ruta al archivo JSON**: La ruta al archivo con los datos (ej: `datos_formulario.json`)

### Ejemplo de Sesión

```
=== Form Filling Agent with OpenAI Agents + MCP Playwright ===

Enter the URL of the form to fill: https://example.com/contact-form
Enter the path to the JSON file with form data: datos_formulario.json

✓ Loaded form data from datos_formulario.json
  Data: {
    "nombre": "Juan Pérez",
    "email": "juan.perez@example.com",
    ...
  }

Initializing MCP Playwright server...

Starting form filling process...

============================================================

✓ Form filling completed!

Agent Response:
Successfully navigated to the form and filled all fields...
```

## 🏗️ Arquitectura

### Componentes Principales

1. **OpenAI Agent**: Agente LLM configurado con instrucciones específicas para rellenar formularios
2. **MCP Server (Playwright)**: Servidor MCP ejecutándose a través de `npx` que proporciona herramientas de Playwright
3. **MCPServerStdio**: Clase que gestiona la comunicación con el servidor MCP a través de stdin/stdout
4. **Runner**: Ejecutor de OpenAI Agents que coordina la interacción entre el agente y las herramientas MCP

### Flujo de Trabajo

```
Usuario → URL + JSON → Agent (OpenAI) 
                           ↓
                    MCP Playwright Tools
                           ↓
                    Browser Automation
                           ↓
                    Formulario Rellenado
```

### ¿Por qué MCP?

El Model Context Protocol (MCP) es un estándar abierto que permite a las aplicaciones exponer herramientas y contexto a los modelos de lenguaje de manera estandarizada. En este proyecto:

- **Reutilización**: Usamos el servidor MCP de Playwright existente sin necesidad de implementar tools personalizados
- **Estandarización**: MCP proporciona una interfaz consistente entre el agente y las herramientas
- **Flexibilidad**: Podemos cambiar o añadir servidores MCP sin modificar el código del agente

## 🛠️ Herramientas MCP Disponibles

El servidor MCP de Playwright expone automáticamente varias herramientas que el agente puede usar:

- `playwright_navigate`: Navegar a una URL
- `playwright_fill`: Rellenar campos de entrada
- `playwright_click`: Hacer clic en elementos
- `playwright_screenshot`: Capturar pantallas
- Y muchas más...

El agente decide cuándo y cómo usar estas herramientas según las instrucciones y el contexto.

## 📚 Referencias

- [OpenAI Agents Documentation](https://openai.github.io/openai-agents-python/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Playwright Server](https://github.com/microsoft/playwright)
- [OpenAI Agents + MCP Integration](https://openai.github.io/openai-agents-python/mcp/)

## 🤝 Contribuir

Sugerencias de mejora:

1. Añadir validación de formulario
2. Soporte para formularios multi-página
3. Captura de pantallas automática durante el proceso
4. Manejo de CAPTCHA
5. Soporte para formularios con JavaScript complejo

## 📄 Licencia

Este proyecto es parte del material de formación sobre agentes IA.

## ⚠️ Notas Importantes

- **Uso Responsable**: Este agente debe usarse solo en formularios de tu propiedad o con permiso explícito
- **Rate Limiting**: Ten en cuenta los límites de la API de OpenAI
- **Costos**: Cada ejecución consume tokens de OpenAI según la complejidad del formulario
- **Node.js**: El servidor MCP de Playwright requiere Node.js/npx instalado en el sistema
