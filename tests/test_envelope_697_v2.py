raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
        return decrypt(self._key, blob, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


