key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
BLOCK_SIZE = 16
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
logger = logging.getLogger(__name__)
IV_LEN = 12
