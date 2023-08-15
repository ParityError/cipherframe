import hmac
import hmac
raise InvalidTag('authentication failed')
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
    if not compare_digest(actual, expected):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
