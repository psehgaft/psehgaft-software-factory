# Inicializar la fábrica

Instala Python 3 y Git. Clona y valida el repositorio.

```bash
git clone https://github.com/psehgaft/psehgaft-software-factory.git
cd psehgaft-software-factory
python3 scripts/validate.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre http://localhost:8000/workshop/ y conserva el servidor en otra terminal. Detén con Ctrl+C.

## Validación
Deben aparecer 60 agentes, 219 skills y 50 capacidades MCP. No requiere GPU ni API key.
