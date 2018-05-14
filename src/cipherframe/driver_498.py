    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
