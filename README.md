<h1 align="center">PPS Functional Tester Board</h1>

<p align="center">
  <strong>Sistema automatizado de testeo funcional de placas electrónicas</strong>
</p>

<p align="center">
  <a href="https://github.com/BaltazarBill/Functional-Tester-Board/actions/workflows/ci.yaml">
    <img alt="Development CI" src="https://github.com/BaltazarBill/Functional-Tester-Board/actions/workflows/ci.yaml/badge.svg?branch=dev">
  </a>
  <a href="https://github.com/BaltazarBill/Functional-Tester-Board/actions/workflows/ci.yaml">
    <img alt="Main CI" src="https://github.com/BaltazarBill/Functional-Tester-Board/actions/workflows/ci.yaml/badge.svg?branch=main">
  </a>
</p>

<p align="center">
  <strong>Revisión:</strong> 1.0.2
  &nbsp; | &nbsp;
  <strong>Diseñador:</strong> Baltazar Bill
</p>

***

## Descripción del proyecto

Proyecto desarrollado en el marco de las **Prácticas Profesionales Supervisadas (PPS)** de la carrera de Ingeniería Electrónica de la Universidad Tecnológica Nacional - Facultad Regional Paraná.

El objetivo es diseñar e implementar un sistema automatizado para el ensayo funcional de placas electrónicas, integrando hardware, firmware, una interfaz mecánica de testeo y software de supervisión.

## Visualización de la PCB

<p align="center">
  <img alt="Vista superior en perspectiva" src="Images/Tester board-angled_top.png" width="45%">
  &nbsp; &nbsp;
  <img alt="Vista inferior en perspectiva" src="Images/Tester board-angled_bottom.png" width="45%">
</p>

***

## Objetivos y funcionalidades

- Acceso a los puntos de prueba mediante pogo pins.
- Medición de tensiones y corrientes de entrada y salida.
- Verificación de las condiciones eléctricas de funcionamiento.
- Ensayos mediante carga electrónica controlada.
- Asistencia en procedimientos de calibración.
- Ensayos sobre fusibles programables.
- Automatización de secuencias de prueba.
- Comunicación con un sistema externo de supervisión.
- Determinación de resultados PASS / FAIL.
- Registro y exportación de los resultados.

## Arquitectura general

```mermaid
flowchart TD
    A[PCB bajo prueba] <-->|Pogo pins| B[Interfaz mecánica de testeo]
    B <--> C[Functional Tester Board]
    C <--> D[Microcontrolador ATmega1280]
    C --- E[Medición de tensión y corriente]
    C --- F[Carga electrónica controlada]
    C --- G[Control y acondicionamiento de señales]
    D <-->|UART| H[Software de supervisión]
    H --> I[Resultados y reportes]
```

## Especificaciones técnicas

| Parámetro | Valor |
| --- | --- |
| Proyecto | PPS Functional Tester |
| Placa | PPS Functional Tester Board |
| Revisión de hardware | 1.0.2 |
| Dimensiones de PCB | 100.0 x 114.0 mm |
| Capas de cobre | 4 |
| Plataforma de diseño | KiCad 10 |
| Generación de documentación | KiBot |
| Automatización | GitHub Actions |
| Diseñador | Baltazar Bill |

***

## Documentación técnica

### Esquemáticos

- [Esquemático eléctrico completo (PDF)](Schematic/Tester%20board-schematic.pdf)

### Fabricación

- [Documento de fabricación (PDF)](Manufacturing/Fabrication/Tester%20board-fabrication.pdf)
- [Archivos Gerber y Excellon (ZIP)](Manufacturing/Fabrication/Tester%20board-GERBERS.zip)
- [Archivos ODB++ (ZIP)](Manufacturing/Fabrication/Tester%20board-odb.zip)
- [Tablas de perforaciones](Manufacturing/Fabrication/Drill%20Tables/)
- [Tabla de impedancias](Manufacturing/Fabrication/Tester%20board-impedance_table.csv)

### Montaje

- [Documento de montaje (PDF)](Manufacturing/Assembly/Tester%20board-assembly.pdf)
- [Lista de materiales - BOM](Manufacturing/Assembly/Tester%20board-bom.csv)
- [Lista de materiales interactiva](Manufacturing/Assembly/Tester%20board-ibom.html)
- [Archivo de posicionamiento - CPL](Manufacturing/Assembly/Tester%20board-CPL.csv)
- [Notas de montaje](Manufacturing/Assembly/Tester%20board-assembly_notes.txt)

### Diseño mecánico

- [Modelo tridimensional STEP](3D/Tester%20board.step)
- [Vista superior de la PCB](Images/Tester%20board-top.png)
- [Vista inferior de la PCB](Images/Tester%20board-bottom.png)

### Verificación y ensayos

- [Reporte ERC](Reports/report_Tester%20board-erc.rpt)
- [Reporte DRC](Reports/report_Tester%20board-drc.rpt)
- [Listado de puntos de prueba](Testing/Testpoints/Tester%20board-testpoints.csv)

### Herramientas de visualización

- [Navegador de documentación HTML](index.html)
- [Historial visual del diseño - KiRI](KiRI/index.html)

Los visualizadores HTML pueden descargarse y abrirse localmente.

***

## Estructura del repositorio

```text
.
|-- .github/workflows/              Automatización CI/CD
|-- docker/                         Imagen Docker personalizada
|-- 3D/                             Modelo STEP de la PCB
|-- 3D_Models/                      Modelos 3D de componentes
|-- Computations/                   Cálculos de ingeniería
|-- HTML/                           Navegador de documentación
|-- Images/                         Renderizados de la PCB
|-- kibot_resources/                Recursos y plantillas KiBot
|-- kibot_yaml/                     Configuración de KiBot
|-- KiRI/                           Historial visual del diseño
|-- Logos/                          Recursos gráficos
|-- Manufacturing/
|   |-- Assembly/                   Documentación de montaje
|   |-- Fabrication/                Documentación de fabricación
|-- Reports/                        Reportes ERC y DRC
|-- Schematic/                      Esquemáticos PDF
|-- Templates/                      Plantillas de documentación
|-- TestBoard_FootPrintLib.pretty/  Biblioteca de huellas
|-- Testing/                        Documentación de ensayos
|-- TesterBoard_SchemSymLib.kicad_sym
|-- Tester board.kicad_pcb
|-- Tester board.kicad_sch
|-- Tester board.kicad_pro
|-- CHANGELOG.md
|-- README.md
```

## Control de versiones

El historial de modificaciones del proyecto se registra en [CHANGELOG.md](CHANGELOG.md).

Las versiones oficiales y sus correspondientes paquetes de documentación se encuentran en la sección [Releases](https://github.com/BaltazarBill/Functional-Tester-Board/releases).

***

<p align="center">
  <strong>PPS Functional Tester Board</strong><br>
  Ingeniería Electrónica - UTN Facultad Regional Paraná<br>
  Desarrollado por Baltazar Bill
</p>

<p align="center">
  <em>Documentación generada automáticamente mediante KiBot y GitHub Actions.</em>
</p>
