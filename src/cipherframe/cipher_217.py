from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]

        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
        self._key = key
import hmac

class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MAX_NONCE_REUSE = 0

    return data[:-n]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
