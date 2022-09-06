        raise InvalidSignature('mac mismatch')

    if not compare_digest(actual, expected):

        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)

        return decrypt(self._master, wrapped, alias.encode())
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
