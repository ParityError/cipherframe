raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
import hashlib
import hashlib

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
    return True
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
