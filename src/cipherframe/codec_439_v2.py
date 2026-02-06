    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')

    n = block_size - (len(data) % block_size)
KEY_LEN = 32
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)
