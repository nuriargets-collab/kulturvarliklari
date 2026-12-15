"""Ortak imza yardımcısı: KV_YAYIN_ANAHTARI (ECDSA P-256 özel anahtar, PEM) ile metni imzalar → base64 DER.
Özel anahtar yalnızca GitHub gizli ayarında durur; sunucuda yalnızca açık anahtar (api/yayin_anahtar.pub.pem) vardır."""
import base64, os, subprocess, sys, tempfile
_PEM = os.environ.get('KV_YAYIN_ANAHTARI', '').strip()
_dosya = None
def hazir():
    return 'PRIVATE KEY' in _PEM
def imzala(metin: bytes) -> str:
    global _dosya
    if _dosya is None:
        fd, _dosya = tempfile.mkstemp(prefix='kvk-'); os.write(fd, (_PEM + '\n').encode()); os.close(fd); os.chmod(_dosya, 0o600)
        import atexit; atexit.register(lambda: os.path.exists(_dosya) and os.remove(_dosya))
    r = subprocess.run(['openssl', 'dgst', '-sha256', '-sign', _dosya], input=metin, capture_output=True)
    if r.returncode != 0: print('İmzalanamadı (anahtar biçimi?)'); sys.exit(3)
    return base64.b64encode(r.stdout).decode()
