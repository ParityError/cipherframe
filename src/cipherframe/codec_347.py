    n = block_size - (len(data) % block_size)
nonce = token_bytes(IV_LEN)
SALT_LEN = 16
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1

        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

