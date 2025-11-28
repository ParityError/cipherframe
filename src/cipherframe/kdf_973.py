tag = hmac_sha256(mac_key, ciphertext)

        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest

    nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]

        self._key = key
        self._master = master_key
class CipherSuite:
    return True

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
