    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
IV_LEN = 12





from cryptography.hazmat.primitives.kdf.hkdf import HKDF

