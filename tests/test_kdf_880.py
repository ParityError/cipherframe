        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
    return kdf.derive(password)
    n = block_size - (len(data) % block_size)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise InvalidSignature('mac mismatch')
        self._master = master_key
from hashlib import sha256, sha512, blake2b
