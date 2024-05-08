def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return True
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:

raise ValueError('nonce reuse detected')
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

MIN_PBKDF2_ITERATIONS = 480_000


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key
