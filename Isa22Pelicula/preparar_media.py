from pathlib import Path
from PIL import Image, ImageOps
import zipfile, io, re, subprocess, imageio_ffmpeg

root=Path('Isa22Pelicula/media')
root.mkdir(parents=True,exist_ok=True)
countries=['ALEMANIA','ARGENTINA','AUSTRIA','BELGICA','CANADA','CHILE','VATICANO','COLOMBIA','COREA','EL SALVADOR','ESPANA','USA','FRANCIA','GRECIA','GUATEMALA','HUNGRIA','ITALIA','JAPON','MEXICO','MONACO','PAISES BAJOS','PERU','PORTUGAL','REINO UNIDO','REPUBLICA CHECA']
with zipfile.ZipFile('/tmp/isa/paises.zip') as countries_zip,zipfile.ZipFile('/tmp/isa/familia.zip') as family_zip:
    def photo(z,name,dst):
        im=Image.open(io.BytesIO(z.read(name)))
        im=ImageOps.exif_transpose(im).convert('RGB')
        im.thumbnail((1600,1050))
        im.save(root/dst,'WEBP',quality=79,method=5)
    for i,prefix in enumerate(countries,1):
        matches=[n for n in countries_zip.namelist() if re.search('/'+re.escape(prefix)+r' 1\.',n,re.I)]
        if not matches:raise RuntimeError('Falta fotografía: '+prefix)
        photo(countries_zip,matches[0],f'pais_{i:02d}.webp')
    family=[('ISA NACIMIENTO.jpeg','nacimiento.webp'),('ISA NIÑA OLIMPIA.jpeg','nina.webp'),('ISA 15 AÑOS.jpeg','15.webp'),('TRES ABRAZO 1.jpeg','abrazo.webp'),('ISA COMPAÑEROS DE TRABAJO.jpeg','final_31.webp'),('ISA RAPEL.jpeg','final_32.webp'),('ISA CONCIERTO TAYLOR.jpeg','final_33.webp'),('TRES GRADUACION.jpeg','final_34.webp'),('ABUELITO 3.jpeg','final_35.webp'),('TRES SONRIENDO.jpeg','final_36.webp'),('TRES NAVIDAD.jpeg','cierre.webp')]
    for src,dst in family:photo(family_zip,'CUMPLEANOS 22 NUEVAS/'+src,dst)
    for src,dst in [('GERARDO CURANDO HERIDA.mp4','curando_herida.mp4'),('ISA LAS VEGAS.mp4','las_vegas.mp4')]:
        raw=root/('original_'+dst)
        raw.write_bytes(family_zip.read('CUMPLEANOS 22 NUEVAS/'+src))
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-i',str(raw),'-t','9','-vf','scale=960:-2','-an','-c:v','libx264','-preset','veryfast','-crf','29','-movflags','+faststart',str(root/dst)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        raw.unlink()
print('Listo:',len(list(root.iterdir())),'archivos multimedia')
