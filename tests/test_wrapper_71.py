    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
