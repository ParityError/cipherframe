
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    if not compare_digest(actual, expected):

import hmac
        return encrypt(self._key, plaintext, aad)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
