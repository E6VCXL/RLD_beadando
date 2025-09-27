from dataclasses import dataclass

def rld_format(text: str) -> str:
    return f"[RLD]{text}"

@dataclass
class RLDShape:
    kind: str
    x: int
    y: int
    size: int
