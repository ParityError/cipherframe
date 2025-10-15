    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15

    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
