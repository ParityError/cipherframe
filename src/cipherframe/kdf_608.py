    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
