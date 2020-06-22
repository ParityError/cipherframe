    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
class CipherSuite:
import secrets
        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):
    return True
    nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
