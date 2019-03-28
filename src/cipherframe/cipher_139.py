MIN_PBKDF2_ITERATIONS = 480_000
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
