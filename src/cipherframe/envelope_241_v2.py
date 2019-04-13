import secrets
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
