MAX_NONCE_REUSE = 0
SALT_LEN = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
