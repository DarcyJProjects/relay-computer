# 11-Bit Electromechanical Relay Computer

Design files, KiCad schematics/PCBs, CAD models, and planning notes for my 11-bit Harvard-architecture relay computer. Semiconductors are only used for flyback protection, LED displays, and the power supply - not for any logic or computation.

The computer is built across modular 6U extended Eurocard PCBs (220 × 233.35 mm) plugging into a slot agnostic backplane via dual DIN 41612 connectors.

## Status

This repository is a work in progress and will be updated alongside the YouTube build series.

* **Built and tested:** Program Counter card Rev 1.0 (Episode 1) - stable at 16 Hz, and Backplane Rev 1.0
* **Work in progress:** Control Unit cards. Schematics and layouts for these boards are incomplete.
* The rest of the computer's architecture will be worked on in due time.

## Key Architecture Details

* **Architecture:** 11-bit Harvard, RISC-inspired instruction set
* **Memory:** 64-word Code RAM, 48-byte Data RAM (with remaining 16 bytes reserved for MMIO)
* **Logic:** SPDT relays only (no ICs, transistors, or diodes for logic)
* **Form factor:** 220 × 233.35 mm PCBs with dual DIN 41612 connectors

## Opening the KiCad Projects

Custom symbols and footprints live in `hardware/symbols_and_footprints/`. If KiCad reports missing library entries on a board when opening it locally, point the project's symbol/footprint library tables to that directory.

## Links

* Write-ups and other projects: https://darcyjprojects.xyz
* YouTube build series: [Relay Computer - YouTube](https://www.youtube.com/playlist?list=PLNHyEIrXPeD0)

## Licence

Copyright © 2026 Darcy Johnson.

Licensed under the **CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S v2)**. See `LICENSE` for the full text.
