    return hmac.new(key, payload, hashlib.sha256).digest()

tag = hmac_sha256(mac_key, ciphertext)

        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

