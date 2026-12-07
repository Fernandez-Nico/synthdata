#  synthdata

> Generador CLI rápido y determinista de datos sintéticos realistas en **JSON**, **CSV** y **SQL** a partir de esquemas declarativos.

![Estado](https://img.shields.io/badge/estado-en_desarrollo-yellow)
![Licencia](https://img.shields.io/badge/licencia-MIT-blue)

##  Características principales

- **Esquemas declarativos:** Define tus tablas, tipos de datos, rangos y distribuciones con pesos en un archivo JSON.
- **Coherencia entre campos:** Genera correos electrónicos derivados del nombre/apellido o fechas secuenciales válidas.
- **Soporte relacional:** Mantén la integridad referencial entre múltiples tablas mediante claves foráneas reales.
- **Reproducibilidad (`--seed`):** Usa una semilla fija para obtener exactamente los mismos datos en tus entornos de prueba y CI/CD.
- **Múltiples formatos:** Exporta directamente a `JSON`, `CSV` o sentencias `SQL` (`INSERT INTO`).

---

## Uso rápido

```bash
# Generar 1.000 registros en formato SQL con semilla fija
synthdata --schema examples/usuarios.json --rows 1000 --format sql --seed 42 --out seed.sql
```

### Ejemplo de esquema (`examples/usuarios.json`)

```json
{
  "table": "usuarios",
  "fields": {
    "id": { "type": "uuid" },
    "nombre": { "type": "first_name" },
    "apellido": { "type": "last_name" },
    "email": { "type": "email_from", "sources": ["nombre", "apellido"] },
    "edad": { "type": "int", "min": 18, "max": 75 },
    "rol": { "type": "enum", "values": ["admin", "editor", "viewer"], "weights": [0.1, 0.3, 0.6] },
    "creado_en": { "type": "date", "from": "2024-01-01", "to": "2026-12-01" }
  }
}
```

### Ejemplo de salida (`SQL`)

```sql
INSERT INTO usuarios (id, nombre, apellido, email, edad, rol, creado_en) VALUES
('550e8400-e29b-41d4-a716-446655440000', 'Lucía', 'Martínez', 'lucia.martinez@example.com', 29, 'editor', '2025-04-12'),
('6ba7b810-9dad-11d1-80b4-00c04fd430c8', 'Carlos', 'Ruiz', 'carlos.ruiz@example.com', 41, 'viewer', '2026-01-19');
```

---

##  Instalación

```bash
# Clonar el repositorio
git clone https://github.com/Fernandez-Nico/synthdata.git
cd synthdata

# [Sustituye esta línea por tu comando de compilación o ejecución]
```

---

##  Roadmap

- [x] Parser de esquemas JSON y tipos primitivos (`int`, `float`, `string`, `bool`, `enum`)
- [x] Exportación a JSON y CSV
- [ ] Generación determinista mediante `--seed`
- [ ] Campos dependientes (`email_from`, rangos de fechas)
- [ ] Relaciones entre múltiples tablas (Foreign Keys)
- [ ] Exportador a SQL y benchmarks de rendimiento

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.



