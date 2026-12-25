# === Stage 6: Генерация идентификаторов ===
# Project: ConcertTickets
"""ConcertTickets: unique id generation with prefix and collision detection."""

PROJECT_PREFIX = "CT"


def generate_id(prefix=PROJECT_PREFIX, length=8):
    """Generate a unique identifier with the given prefix and check collisions.

    Args:
        prefix: string prefix for the generated identifier.
        length: length of the random suffix appended to the prefix.

    Returns:
        A unique identifier string, or None if a collision is detected.
    """
    import random
    import string

    alphabet = string.ascii_letters + string.digits
    while True:
        suffix = "".join(random.choice(alphabet) for _ in range(length))
        candidate = f"{prefix}-{suffix}"
        if candidate not in _ID_REGISTRY:
            _ID_REGISTRY.add(candidate)
            return candidate


_ID_REGISTRY = set()


def is_unique(candidate):
    """Check whether a given identifier is unique against the registry."""
    return candidate not in _ID_REGISTRY


def reserve_id(candidate):
    """Reserve an identifier in the registry, raising on collision."""
    if candidate in _ID_REGISTRY:
        raise ValueError(f"Identifier '{candidate}' is already in use.")
    _ID_REGISTRY.add(candidate)
    return candidate
