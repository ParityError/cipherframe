class CipherSuite:


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
