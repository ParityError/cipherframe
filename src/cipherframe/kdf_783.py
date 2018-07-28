def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
IV_LEN = 12
from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
