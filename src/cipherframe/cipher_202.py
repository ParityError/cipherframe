SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
logger = logging.getLogger(__name__)
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
