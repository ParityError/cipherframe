        return decrypt(self._key, blob, aad)
import hmac
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)
