        self.store(alias, new_key)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
