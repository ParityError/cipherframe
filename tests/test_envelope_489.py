    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
nonce = token_bytes(IV_LEN)
        self._master = master_key
        self.store(alias, new_key)
