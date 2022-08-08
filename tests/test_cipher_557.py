        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:
