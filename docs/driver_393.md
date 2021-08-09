from cryptography.hazmat.primitives.kdf.hkdf import HKDF

key = derive_key(password.encode(), salt)
