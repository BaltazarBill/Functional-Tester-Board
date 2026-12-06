
<p align="center" width="100%">
  <img alt="Logo" width="33%" src="Logos/dummy_logo.svg">
</p>

<h1 align="center">${BOARD_NAME}</h1>

<p align="center" width="100%">
  <a href="${GIT_URL}/actions/workflows/ci.yaml">
    <img alt="CI Badge" src="${GIT_URL}/actions/workflows/ci.yaml/badge.svg?branch=">
  </a>
</p>

<p align="center" width="100%">
    <img src="Images/dummy_image.png">
</p>

***

<p align="center">
  <img alt="3D Top Angled" src="${png_3d_viewer_angled_top_outpath}" width="45%">
&nbsp; &nbsp; &nbsp; &nbsp;
  <img alt="3D Bottom Angled" src="${png_3d_viewer_angled_bottom_outpath}" width="45%">
</p>

***

## SPECIFICATIONS

| Parameter | Value |
| --- | --- |
| Dimensions | ${bb_w_mm} × ${bb_h_mm} mm |

***

## DIRECTORY STRUCTURE

    .
    ├─ Computations       # Cálculos diversos
    ├─ HTML               # Archivos HTML de la página web generada
    ├─ Images             # Imágenes y renderizados
    │
    ├─ kibot_resources    # Recursos externos para KiBot
    │  ├─ colors          # Esquema de colores para KiCad
    │  ├─ fonts           # Fuentes tipográficas utilizadas en el proyecto
    │  ├─ scripts         # Scripts externos utilizados con KiBot
    │  └─ templates       # Plantillas para informes generados por KiBot
    │
    ├─ kibot_yaml         # Archivos YAML de configuración de KiBot
    ├─ KiRI               # Archivos de KiRI (visor de diferencias de PCB)
    │
    ├─ lib                # Bibliotecas de huellas y símbolos de KiCad
    │  ├─ 3d_models       # Modelos 3D de componentes
    │  ├─ lib_fp          # Bibliotecas de huellas
    │  └─ lib_sym         # Bibliotecas de símbolos
    │
    ├─ Logos              # Logotipos
    │
    ├─ Manufacturing      # Documentación de montaje y fabricación
    │  ├─ Assembly        # Documentación de montaje (BOM, posiciones, notas)
    │  │
    │  └─ Fabrication     # Documentación de fabricación (ZIP, notas)
    │     ├─ Drill Tables # Tablas de perforaciones en formato CSV
    │     └─ Gerbers      # Archivos Gerber
    │
    ├─ Report             # Informes de verificación ERC/DRC
    ├─ Schematic          # Esquemático en formato PDF
    ├─ Templates          # Plantillas de rótulos de planos
    ├─ Testing
    │  └─ Testpoints      # Tablas de puntos de prueba
    │
    └─ Variants           # Archivos generados para las variantes de montaje
