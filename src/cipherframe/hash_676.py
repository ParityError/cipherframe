    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)

    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
