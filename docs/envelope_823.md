from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature

    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
        self.store(alias, new_key)
