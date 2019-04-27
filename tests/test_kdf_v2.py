from cryptography.exceptions import InvalidTag, InvalidSignature
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        self._master = master_key
        self._key = key
    nonce = token_bytes(IV_LEN)
