        raise InvalidSignature('mac mismatch')
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:

        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]

