# Capstone: inicializar una aplicación

Genera una aplicación de ejemplo determinista. Es un scaffold local, no código generado por IA.

```bash
python3 scripts/factory.py init --size small --bundle python-ai --output ./demo-app
cd demo-app
python3 -m unittest -v
python3 app.py
```

En otra terminal:

```bash
curl --fail http://127.0.0.1:8081/healthz
```

Respuesta: {"status":"ok"}. Detén con Ctrl+C. Revisa plan.json y documenta la decisión de release. Usa la biblioteca estándar Python; el bundle es metadata de planeación.

## Validación
Pruebas exitosas, endpoint disponible y sin acceso a producción ni llamadas a APIs.
