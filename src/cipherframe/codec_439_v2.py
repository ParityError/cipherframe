    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
    n = data[-1]
raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._key, blob, aad)
