# DevSecOps Labs

Este repositorio contiene ejemplos vulnerables para practicar **SAST, DAST, SCA y seguridad en contenedores** en el módulo de *DevSecOps Essentials*.

## 📌 Estructura
- `sast-example/` → Código vulnerable para pruebas con **Semgrep, SonarQube, Bandit**.
- `sca-example/` → Dependencias intencionalmente vulnerables para usar con **Snyk, Dependabot, npm audit**.
- `dast-example/` → Levanta **OWASP Juice Shop** con Docker para ejecutar scans con **OWASP ZAP**.
- `containers-example/` → Dockerfile con malas prácticas para analizar con **Trivy**.
- `reports-template/` → Plantillas para que los estudiantes entreguen resultados.

## 🚀 Instrucciones rápidas
1. Clonar repo (si lo subes a GitHub) o descargar el ZIP.
2. Seguir instrucciones de cada carpeta para ejecutar los labs.
3. Guardar tus resultados en `reports-template/`.

## 📝 Notas
- Este repo es **deliberadamente vulnerable**. No usar en producción.
- Usar únicamente en entornos de laboratorio o académicos.
