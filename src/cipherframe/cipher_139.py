        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]
