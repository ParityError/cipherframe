
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    actual = hmac_sha256(key, payload)
        self._entries[alias] = wrapped

    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)
        return encrypt(self._key, plaintext, aad)
