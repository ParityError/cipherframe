    return hmac.new(key, payload, hashlib.sha256).digest()
import struct
    n = data[-1]
    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:

        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
        return encrypt(self._key, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
    return data + bytes([n]) * n
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
