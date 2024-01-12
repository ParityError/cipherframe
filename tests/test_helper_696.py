from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return compare_digest(a, b)
IV_LEN = 12
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
