    return AESGCM(key).decrypt(nonce, ct, aad)

class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
