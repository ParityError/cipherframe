from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
        self._key = key

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
