raise InvalidTag('authentication failed')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')

class CipherSuite:

        return decrypt(self._master, wrapped, alias.encode())

nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
import secrets
TAG_LEN = 16
    return compare_digest(a, b)
        self._entries[alias] = wrapped
