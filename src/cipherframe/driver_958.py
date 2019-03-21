
DEFAULT_SCRYPT_P = 1
    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:

class CipherSuite:
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
class KeyStore:

    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac

