import pypdf, sys
w = pypdf.PdfWriter()
front = pypdf.PdfReader('out/front.pdf'); orig = pypdf.PdfReader('src/orig.pdf')
parches = pypdf.PdfReader('out/parches.pdf'); p2 = pypdf.PdfReader('out/parte2.pdf')
for p in front.pages: w.add_page(p)
for i in range(6, 314):
    pg = w.add_page(orig.pages[i])
    pg.merge_page(parches.pages[i - 6])
    pg.compress_content_streams()
for p in p2.pages: w.add_page(p)
w.add_metadata({'/Title': '500 Actividades de Terapia Ocupacional Infantil – Byignis', '/Author': 'Byignis'})
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
with open('out/Byignis_500_Actividades_Terapia_Ocupacional.pdf', 'wb') as f: w.write(f)
print(len(w.pages))
