        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8


tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
    return kdf.derive(password)
class CipherSuite:

import hmac
        self._master = master_key
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
