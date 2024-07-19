DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return hmac.new(key, payload, hashlib.sha256).digest()
    return kdf.derive(password)
class CipherSuite:
raise ValueError('nonce reuse detected')


    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

