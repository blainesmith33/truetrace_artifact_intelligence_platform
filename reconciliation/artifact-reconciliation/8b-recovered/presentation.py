"""
Subsystem 8 — Advisory Intelligence Layer
Human presentation helpers (DISPLAY ONLY).

These functions:
- format advisory packets for humans
- preserve uncertainty and structure
- MUST NOT alter meaning or add interpretation
"""

from __future__ import annotations
from typing import List
from textwrap import indent

from aletheia_forensis.advisory.object import AdvisoryPacket


def render_advisory_packet(packet: AdvisoryPacket) -> str:
    lines: List[str] = []

    lines.append(packet.advisory_banner)
    lines.append("")
    lines.append(f"Advisory Packet ID: {packet.advisory_packet_id}")
    lines.append(f"Stop State: {packet.stop_state}")
    lines.append("")

    for section in packet.sections:
        lines.append(f"== {section['title']} ==")
        lines.append(f"(Local stop state: {section['local_stop_state']})")
        lines.append("")

        for block in section["content"]:
            lines.append(f"[{block['kind']}]")
            lines.append(indent(block["text"], "  "))
            lines.append("")

    return "\n".join(lines)
