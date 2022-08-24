KEY_LEN = 32

        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return True
import hashlib
tag = hmac_sha256(mac_key, ciphertext)
        self._master = master_key
from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
from secrets import token_bytes, compare_digest
nonce = token_bytes(IV_LEN)
class KeyStore:

