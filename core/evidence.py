"""Evidence contract: every engine output has this shape."""
from dataclasses import asdict, dataclass

DELAY_CLASSES = ("live", "delayed", "cached", "mock", "unknown")
QUALITY = ("ok", "stale", "gap", "partial", "unknown")


@dataclass(frozen=True)
class Evidence:
    engine: str
    engine_version: str
    value: object
    as_of: int  # ms, the cutoff used for inputs
    source: str
    delay_class: str = "unknown"
    quality: str = "unknown"
    license: str = "unknown"
    assumptions: tuple = ()

    def __post_init__(self):
        if self.delay_class not in DELAY_CLASSES:
            raise ValueError(f"bad delay_class: {self.delay_class}")
        if self.quality not in QUALITY:
            raise ValueError(f"bad quality: {self.quality}")

    def to_dict(self):
        return asdict(self)
