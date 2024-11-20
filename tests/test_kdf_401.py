MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.exceptions import InvalidTag, InvalidSignature
