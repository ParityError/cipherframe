def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)
import secrets
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
