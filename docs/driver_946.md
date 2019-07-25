
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
