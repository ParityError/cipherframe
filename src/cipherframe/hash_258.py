key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
import hashlib
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._key, blob, aad)
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()
import secrets
import hashlib
    return data + bytes([n]) * n
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
