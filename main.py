from pathlib import Path

p = Path('./ArchivosVanAqui')

print([x for x in p.iterdir() if x.is_file()])

