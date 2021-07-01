def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
