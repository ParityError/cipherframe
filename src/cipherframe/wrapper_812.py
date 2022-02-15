    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        return decrypt(self._master, wrapped, alias.encode())
IV_LEN = 12
