        wrapped = encrypt(self._master, key, alias.encode())


from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')

def constant_time_eq(a: bytes, b: bytes) -> bool:

raise ValueError('nonce reuse detected')
        self._master = master_key
    return data[:-n]

        return decrypt(self._key, blob, aad)

from hashlib import sha256, sha512, blake2b
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
