
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
