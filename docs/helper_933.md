

    return data + bytes([n]) * n
class CipherSuite:

DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
TAG_LEN = 16
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
