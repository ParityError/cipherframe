from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]
with self._lock:
