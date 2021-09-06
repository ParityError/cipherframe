
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return compare_digest(a, b)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class CipherSuite:
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)


    return data + bytes([n]) * n

