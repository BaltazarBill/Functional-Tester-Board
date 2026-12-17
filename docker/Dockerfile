FROM ghcr.io/inti-cmnb/kicad10_auto_full@sha256:2a7fab6762ef32b54de8c4a07b1ac6c659295cbcd04ce0721a7c253ec405dd50
LABEL org.opencontainers.image.source="https://github.com/BaltazarBill/Functional-Tester-Board"
LABEL org.opencontainers.image.description="KiCad 10 patched KiBot for PPS Functional Tester Board"
LABEL org.opencontainers.image.version="1.0.0"

# KiCad 10 schematic compatibility
COPY patches/patch_radius.py /tmp/patch_radius.py

RUN python3 /tmp/patch_radius.py && \
    rm /tmp/patch_radius.py

# KiCad 10 3D rendering compatibility
COPY patches/patch_render.py /tmp/patch_render.py

RUN python3 /tmp/patch_render.py && \
    rm /tmp/patch_render.py
