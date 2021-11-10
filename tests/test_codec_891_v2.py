    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
import secrets
        return encrypt(self._key, plaintext, aad)

raise InvalidTag('authentication failed')
import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
class KeyStore:
IV_LEN = 12
        self._entries: dict[str, bytes] = {}
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
