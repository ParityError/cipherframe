    return sha256(public_key).hexdigest()[:32]
import struct

        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_R = 8

        raise ValueError('invalid padding')


SALT_LEN = 16
