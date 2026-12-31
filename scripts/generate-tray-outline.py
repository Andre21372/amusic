#!/usr/bin/env python3
"""Derive the GNOME outline from the shared tray symbol."""

from pathlib import Path
import xml.etree.ElementTree as ET


source_dir = Path(__file__).resolve().parent.parent / "assets" / "source"
namespace = "http://www.w3.org/2000/svg"
ET.register_namespace("", namespace)
symbol = ET.parse(source_dir / "amusic-tray-symbol.svg").getroot()
outline = ET.Element(symbol.tag, symbol.attrib)
for path in symbol:
    path.set("fill", "#ffffff")
    path.set("stroke", "#171717")
    path.set("stroke-width", "3.5")
    path.set("paint-order", "stroke fill")
    path.set("stroke-linejoin", "round")
    outline.append(path)
ET.indent(outline)
ET.ElementTree(outline).write(
    source_dir / "amusic-tray-outline.svg", encoding="UTF-8", xml_declaration=True,
)
