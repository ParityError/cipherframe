
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')

    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
