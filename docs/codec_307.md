        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:

        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
