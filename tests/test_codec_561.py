def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
