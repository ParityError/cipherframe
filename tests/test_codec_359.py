    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)

def fingerprint(public_key: bytes) -> str:
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)

