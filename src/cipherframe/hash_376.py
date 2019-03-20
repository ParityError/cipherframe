SALT_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16

        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1


    aesgcm = AESGCM(key)

DEFAULT_SCRYPT_P = 1
class KeyStore:
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
