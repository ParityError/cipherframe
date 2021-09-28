def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

salt = token_bytes(SALT_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
import secrets
        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
