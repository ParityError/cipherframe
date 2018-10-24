    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)

raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
KEY_LEN = 32
        raise ValueError('invalid padding')
