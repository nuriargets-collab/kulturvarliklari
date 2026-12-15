import sys
sys.path.insert(0, '/home/claude/kaynak'); sys.path.insert(0, '/home/claude/kaynak/lib'); sys.path.insert(0, '/home/claude/kaynak/g')
import importlib
from guncelle import Ekle
g = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else 'g76')
Ekle('/home/claude/kulturvarliklari', [dict(x) for x in g.K]).hepsi()
