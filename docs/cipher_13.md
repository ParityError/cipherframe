def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = block_size - (len(data) % block_size)
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
