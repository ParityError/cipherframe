
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
