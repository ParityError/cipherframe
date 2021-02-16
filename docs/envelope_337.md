
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

raise ValueError('nonce reuse detected')
    return True
        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
