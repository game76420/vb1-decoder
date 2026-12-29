import importlib.util, struct, collections, os, sys
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
# find analyze internals: use NE parser functions? inspect names
print([n for n in dir(D) if 'ne_' in n.lower() or n.startswith('NE') or 'parse_ne' in n or 'resources' in n][:50])
print([n for n in dir(D) if not n.startswith('__')][:80])
