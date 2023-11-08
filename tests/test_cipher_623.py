
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
