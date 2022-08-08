        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
    nonce = token_bytes(IV_LEN)

