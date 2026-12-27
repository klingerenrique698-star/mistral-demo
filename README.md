# mistral-demo

Ejemplo mínimo de chat completion con el SDK oficial de Python de Mistral.

## Requisitos

- Python 3.10 o posterior.
- Una clave API de Mistral Studio.

## Configuración

1. Abre [Studio > API keys](https://console.mistral.ai/api-keys), selecciona **New key**, asigna un nombre y una fecha de expiración, y crea la clave. Copia la clave inmediatamente: solo se muestra una vez.
2. Desde la terminal, exporta la clave en la sesión actual:

   ```bash
   export MISTRAL_API_KEY="tu-clave-api"
   ```

3. Instala el SDK oficial:

   ```bash
   python -m pip install "mistralai>=2"
   ```

## Ejecutar

Desde la carpeta del proyecto:

```bash
python main.py
```

El script lee `MISTRAL_API_KEY` del entorno, usa el modelo `mistral-5-0-flash` y muestra la respuesta del asistente.

Documentación: [Chat completions](https://docs.mistral.ai/inference/conversations/chat-completion) y [Create your first API key](https://docs.mistral.ai/getting-started/quickstarts/studio/activate-and-generate-api-key).
