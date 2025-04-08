from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
        self._master = master_key
from secrets import token_bytes, compare_digest
