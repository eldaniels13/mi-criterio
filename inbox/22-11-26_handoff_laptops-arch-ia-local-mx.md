# 22-11-26 — Guía externa: laptops para Arch Linux e IA local en México

**Fecha de corte:** 2026-11-22 · **Herramienta:** fuente externa (documento markdown; autor y herramienta no declarados)
**Lente(s):** P2 principal × P4 (BBB/presupuesto) × P8 (hardware/Linux)
**Estado global:** 🟡 capturado, sin verificar — no es criterio canónico todavía

---

## 1 · Objetivo y motivación

**Objetivo:** conservar íntegra una guía de mercado (equipos nuevos y reacondicionados en México) para reemplazar o ampliar `fibonacci` como estación semimóvil Arch + IA local.

**Motivación:** `fibonacci` (Dell Latitude 5400, i7-8665U, 31 GB RAM, UHD 620) acumula desgaste físico (98 °C con 45 s de carga trivial, pila CMOS CR-2032 pendiente de reemplazo, batería con 66.6 % de salud y origen reacondicionado) y su techo de inferencia está medido: 1.5 tok/s de generación con `deepseek-coder:6.7b`. La ruta D9 ya definió Nivel 0→3.

| Driver | Detalle |
|---|---|
| Reemplazo eventual | no decidido; D2/D9 siguen vigentes ("no comprar sin uso diario comprobado") |
| Formato | estación semimóvil: un solo cable USB-C/Thunderbolt con PD + doble HDMI (hub UGREEN actual) |
| Criterio de compra | BBB (máx. funcionalidad técnica / costo) + compatibilidad Arch/Linux |

---

## 2 · Estado real verificado al cerrar

| Componente | Estado | Verificado cómo |
|---|---|---|
| Documento recibido | ✅ íntegro | 69 líneas, copiado verbatim en §8 |
| Precios MX | 🔴 sin verificar | el documento no cita fuente ni fecha de cotización |
| Modelos y especificaciones | 🟡 plausibles, sin contrastar | no se consultó ficha oficial ni review |
| Hardware comprado | ❌ nada | decisión no tomada |

**Lo que NO quedó resuelto:** origen real de las cifras; vigencia de precios; compatibilidad Linux de cada modelo; costo puesto en México del Framework; comparación formal contra Nivel 1 (mini PC) y Nivel 2 (eGPU).

---

## 3 · Archivos tocados — con ruta verificada

| Ruta | Acción | Qué cambió y por qué |
|---|---|---|
| `inbox/22-11-26_handoff_laptops-arch-ia-local-mx.md` | creado | copia verbatim de la guía + encuadre para triage |
| `_index.md` | modificado | fila en Capa 1, estado `pendiente` |

**Cambios fuera del repo:** ninguno. El original sigue en `~/Downloads/gu_a_de_laptops_para_arch_linux_e_ia_local_en_m_xico.md` (no se movió ni borró).

---

## 4 · Evaluado y descartado

Nada ejecutado ni comprado. Evaluación inicial **no vinculante** (pendiente de verificación):

| Opción / intento | Veredicto | Razón |
|---|---|---|
| Crear doc canónico en `proyectos/P2/` ahora | ❌ no | decisión del usuario 22-11-26: dejar el handoff en inbox; sin precios verificados no hay criterio que consolidar |
| Framework 13 por importación | 🔶 a evaluar | única con 96 GB y modularidad real; el propio documento da un rango inconsistente ($22k–$55k MXN) → costo puesto en México sin calcular |
| ThinkPad T14s | 🔶 a evaluar | RAM soldada contradice el requisito de expansión del propio documento |
| Latitude 5430/5450 | 🔶 a evaluar | 2 SODIMM reales y Thunderbolt 4; es el salto más barato desde `fibonacci` y conserva hub/monitores |
| Workstation con dGPU (P14s/P16/Precision) | 🔶 a evaluar | única ruta CUDA local; pero Nivel 2 (eGPU TB3 + RTX 3060 12 GB, ~$500 USD) ya está definido y es más barato que reemplazar la laptop |

**Suposiciones que resultaron falsas:** ninguna comprobada aún. Ojo: la guía sugiere que una iGPU moderna (Iris Xe/Arc) acelera IA local; en este repo la evidencia es que el cuello es ancho de banda de RAM y CPU, y que una iGPU comparte memoria del sistema (no es VRAM dedicada). No tratarlo como hecho hasta medirlo.

---

## 5 · Decisiones tomadas

- [x] El documento queda como **handoff en `inbox/`**, no como doc canónico — *porque* los precios no tienen fuente ni fecha y el repo no consolida datos no verificados.
- [x] No se reabre D2/D9 (no comprar hardware sin uso diario comprobado) — *porque* esta guía no aporta evidencia de uso, solo opciones de mercado.
- [ ] Destino canónico propuesto: `proyectos/P2/laptops_arch_linux_ia_local_mx.md` — falta verificar precios y decidir si compite con Nivel 1/2.

**Punto ciego [!]:** riesgo de convertir una lista de precios en una decisión de compra antes de validar el cuello de botella real (el repo ya midió que el problema es prefill/throughput, no solo el modelo).

---

## 6 · Siguientes pasos

1. [ ] Cotizar 3 fuentes con fecha (Digitalife, Lenovo MX, Mercado Libre) solo si se abre la decisión de reemplazo; registrar fecha y vendedor.
2. [ ] Verificar en ficha oficial: RAM máxima real, número de ranuras, PD aceptado y salidas de video del USB-C/TB.
3. [ ] Comparar contra D9: Nivel 1 mini PC iGPU (~$300–500 USD) y Nivel 2 eGPU TB3 (~$500 USD) antes de presupuestar laptop.
4. [ ] Mantenimiento primero: pasta térmica + pila CR-2032 (ya en ToDo) — más barato que reemplazar.
5. [ ] Si se consolida: crear el doc P2 y enlazarlo desde `HANDOFF_LLM_agentico_local.md` §5.

**Bloqueadores:** primer ingreso digital activo y evidencia de uso diario (D9).
**Riesgo mayor:** comprar por specs sin medir tok/s reales en el modelo candidato.

---

## 7 · Regla de oro para quien retome esto

1. Los precios de §8 no tienen fuente ni fecha: **verificar antes de usarlos**.
2. Esta guía no cambia D2/D9; el orden sigue siendo mini PC → eGPU → nube por hora.
3. Una iGPU no es VRAM dedicada; no asumir ganancia agéntica sin medir.

---

## 8 · Datos duros a preservar

> Texto original íntegro (69 líneas). No editar; si se destila, conservar modelos, cifras y notas.

---

# Guía de Selección de Laptops para Arch Linux e IA Local (México)

Este documento resume las mejores opciones disponibles en el mercado (tanto nuevas como reacondicionadas en México) diseñadas para ejecutar **Arch Linux**, soportar flujos de trabajo agénticos locales mediante carga por capas (*layer offloading*) y operar como una estación de trabajo semimóvil mediante un solo cable **USB-C / Thunderbolt**.

---

## 1. Requisitos Técnicos del Flujo de Trabajo

* **Sistema Operativo y Privacidad:** Compatibilidad total con el kernel de Linux (específicamente Arch Linux), hardware libre de conflictos de controladores propietarios y baja o nula telemetría a nivel de firmware.
* **Arquitectura para IA Local:** Ejecución de modelos de lenguaje cuantizados mediante técnicas de descarga por capas (*offloading* en RAM/SSD en lugar de depender exclusivamente de VRAM).
  * *Prioridad:* Alta capacidad de expansión de memoria RAM (32 GB a 96+ GB), almacenamiento NVMe M.2 rápido y procesadores con buen rendimiento multinúcleo y gráficos integrados modernos.
* **Conectividad de Estación Semimóvil:** Soporte robusto de **USB-C / Thunderbolt** capaz de gestionar simultáneamente:
  * Entrega de energía (*Power Delivery*) de hasta **100 W** desde un cargador/hub (ej. Ugreen).
  * Salida de video dual hacia monitores externos portátiles (ej. pantallas Yodoit mediante HDMI).
  * Transferencia de datos de alta velocidad.
* **Portabilidad y Resiliencia:** Chasis delgado, ligero y resistente al transporte diario en mochila con protección básica.

---

## 2. Comparativa de Modelos Recomendados

| Modelo | Tipo de GPU | Expansión de RAM | Compatibilidad Linux | Gama / Perfil |
| :--- | :--- | :--- | :--- | :--- |
| **Framework Laptop 13 / 16** | Integrada (Intel Arc / AMD Radeon) o Modular (en versión 16) | **Total** (2 ranuras SODIMM DDR5, hasta 96 GB) | **Nativa / Oficial** (Hardware abierto y modular) | Entusiasta / Modular / Ultradelgada |
| **Dell Latitude Serie 5000** *(5430 / 5450 / 5550)* | Integrada (Intel Iris Xe / Intel Arc) | **Total** (2 ranuras SODIMM reales, hasta 64 GB) | **Certificada** (Soporte oficial Ubuntu/RedHat, nativa en Arch) | Empresarial / Alta durabilidad |
| **Lenovo ThinkPad Serie T** *(T14 / T14s Gen 2 - Gen 5)* | Integrada (Intel Iris Xe / Arc / AMD Radeon) | **Parcial o Soldada** (T14 tiene 1 ranura libre; T14s viene soldada) | **Estándar de Oro** (Certificación oficial y soporte total en kernel) | Empresarial / Ultraligera y resistente |
| **Lenovo ThinkPad Serie P / Dell Precision** *(P14s / P16 / 3000-7000)* | **Dedicada** (NVIDIA RTX / Quadro con soporte MUX/Optimus) | **Alta** (2 a 4 ranuras según modelo, hasta 128 GB) | **Certificada** (Requiere gestión de drivers NVIDIA en Arch) | Estación de Trabajo Móvil (*Workstation*) |

---

## 3. Opciones y Precios de Referencia en México

### A. Equipos Nuevos (Distribuidores y Tiendas Oficiales)

1. **Dell Latitude 5450 (Serie 5000)**
   * **Configuración:** Intel Core Ultra 5 / Ultra 7, 16 GB RAM DDR5 (expandible), 512 GB SSD, gráficos Intel Arc integrados.
   * **Precio estimado:** **$26,000 – $32,400 MXN** (en distribuidores como Digitalife, Nexo Cómputo, Threemedia y Mercado Libre).
   * **Ventaja:** Mantiene dos ranuras SODIMM tradicionales sin memoria soldada, ideal para comprar la versión base y ampliarla por cuenta propia.

2. **Lenovo ThinkPad T14s (Gen 5 / Gen 7)**
   * **Configuración:** Intel Core Ultra 5 / Ultra 7, 32 GB RAM, 1 TB SSD.
   * **Precio estimado:** **$33,200 – $36,000 MXN** (en tienda oficial Lenovo México y distribuidores autorizados).
   * **Ventaja:** Chasis extremadamente ligero y resistente con excelente gestión térmica y autonomía; ideal si se adquiere ya configurada con 32 GB o más de fábrica.

3. **Framework Laptop 13 (Importación)**
   * **Configuración:** Modular (Intel Core Ultra o AMD Ryzen), edición DIY sin RAM/SSD preinstalados o prearmada.
   * **Precio estimado:** **$1,199 – $1,599 USD** de lista (**~$22,000 – $55,000 MXN** puesta en México mediante casillero/importación).
   * **Ventaja:** El máximo exponente en reparabilidad, personalización de puertos físicos y soporte hasta 96 GB de RAM DDR5.

---

### B. Equipos Reacondicionados (Mejor Relación Costo-Beneficio)

1. **Dell Latitude 5430 (Grado A)**
   * **Configuración:** Intel Core i7-1265U (12.ª Gen), 32 GB RAM DDR4, 512 GB NVMe SSD, 2 puertos Thunderbolt 4, HDMI, gráficos Intel Iris Xe.
   * **Precio estimado:** **$8,999 – $15,057 MXN** (en Mercado Libre y tiendas de reacondicionados en México).
   * **Nota:** Las variantes anteriores (Latitude 5410 / 5420 con Core i5 de 10.ª/11.ª Gen) se consiguen entre **$4,999 y $5,500 MXN** y conservan las dos ranuras SODIMM para expandir memoria.

2. **Lenovo ThinkPad T14 / T14s Gen 2**
   * **Configuración:** Intel Core i5 (11.ª Gen) o AMD Ryzen 5 Pro (Serie 5000), 16 GB RAM, 512 GB SSD (algunas variantes incluyen pantalla táctil).
   * **Precio estimado:** **$6,460 – $11,699 MXN** en Mercado Libre.
   * **Nota:** En los modelos T14 estándar, parte de la RAM está soldada y queda 1 ranura libre (máximo 40-48 GB). En los T14s toda la RAM es soldada.

---

## 4. Notas Clave para la Configuración Técnica

* **Gráficos Integrados vs. Dedicados en Arch Linux:** Para el uso de hubs USB-C con doble salida HDMI y carga simultánea de 100 W, los gráficos integrados modernos (**Intel Iris Xe**, **Intel Arc** o **AMD Radeon 680M/780M**) ofrecen una experiencia mucho más estable en Wayland/X11 bajo Arch Linux, evitando problemas de suspensión, consumo energético elevado en reposo y configuración de *PRIME/Optimus*.
* **Desactivación de GPU Dedicada:** Si en el futuro optas por una estación de trabajo con GPU dedicada (como una ThinkPad serie P), asegúrate de que cuente con un **interruptor MUX** en BIOS o soporte para **NVIDIA Advanced Optimus / RTD3** para apagar completamente el chip gráfico dedicado cuando trabajes en batería.
* **Rendimiento en Modelos Locales:** Al ejecutar modelos cuantizados por capas, la velocidad de generación de tokens dependerá directamente del ancho de banda de la memoria RAM (doble canal obligatorio) y de la velocidad de lectura secuencial del SSD M.2 PCIe Gen 4.

---

## 9 · Destino sugerido

**Doc canónico:** `proyectos/P2/laptops_arch_linux_ia_local_mx.md` (nuevo, al abrir la decisión de reemplazo).
**Actualiza `perfil_maestro`:** no — el hardware actual no cambia.
**Código a extraer:** no aplica.
**Insight cross-lens:** P4 (BBB) manda sobre P8 aquí: la opción técnicamente superior (96 GB, modular) no es la de mejor costo puesto en México.
