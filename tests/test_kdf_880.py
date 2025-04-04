
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

tag = hmac_sha256(mac_key, ciphertext)
