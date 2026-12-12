import tempfile,os,shutil
tmp=tempfile.TemporaryDirectory()
shutil.copy('index.html',tmp.name)
os.chdir(tmp.name)
from playwright.sync_api import sync_playwright
from docx import Document
d=Document();p=d.add_paragraph('En el presente ');p.add_run('estudio').bold=True;p.add_run(' usamos ordenadores y vídeos.');d.add_table(1,1).cell(0,0).text='Los costes';d.add_paragraph('«Los costes»');d.add_paragraph('Referencias');d.add_paragraph('Los costes');d.save('./in.docx')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 t=b.new_page();t.set_default_timeout(3000);t.on('pageerror',lambda e:print(e));t.set_content(open('index.html').read())
 def save(n):
  with t.expect_download() as down:t.click('#save')
  down.value.save_as('./'+n+'.docx')
  d=Document('./'+n+'.docx');print([p.text for p in d.paragraphs]);return d
 t.click('#demo');t.click('#run');save('paste')
 t.on('dialog',lambda d:d.accept());t.set_input_files('#file','./in.docx');t.wait_for_selector('text=Los costes',state='attached');t.wait_for_selector('mark')
 d=save('out');assert d.tables[0].cell(0,0).text=='Los costos';assert d.paragraphs[-1].text=='Los costes'
 t.locator('mark').first.click();t.click('#undo');assert save('undo').paragraphs[0].text.startswith('En el presente')
 t.click('#reset')
 sample='Cabe destacar que los 24 participantes no cambiaron (López, 2024).'
 t.fill('#src','\n'.join([sample,sample,'Los ordenadores de la escuela.','«En el presente estudio','los costes son altos».','6. Referencias','Los costes']))
 t.click('#run')
 assert t.locator('aside').count()==1
 t.fill('#query','Cabe destacar que')
 t.press('#query','Enter')
 assert t.inner_text('#hits')=='1 de 2 párrafos'
 d=save('review')
 assert len(d.paragraphs)==7
 assert d.paragraphs[0].text=='Los 24 participantes no cambiaron (López, 2024).'
 assert d.paragraphs[2].text=='Las computadoras de la escuela.'
 assert d.paragraphs[4].text=='los costes son altos».'
 assert d.paragraphs[6].text=='Los costes'
 t.click('#reset')
 t.fill('#src','El equipo hizo pruebas. El equipo revisó datos. El equipo buscó mejorar la eficacia.\n«Mejorar la eficacia» es el título.\nPara efectuar el cálculo de la media se usaron 24 registros.')
 t.click('#run')
 assert t.locator('aside').count()==1
 assert 'Tres oraciones' in t.inner_text('aside')
 assert 'eficacia' in t.inner_text('aside')
 t.click('aside button')
 t.fill('#edit','El equipo revisó los datos.')
 t.click('#dialog button.primary')
 t.locator('aside').wait_for(state='detached')
 d=save('ritmo')
 assert d.paragraphs[0].text=='El equipo revisó los datos.'
 assert d.paragraphs[2].text=='Para calcular la media se usaron 24 registros.'
 assert t.evaluate("rhythm('palabra '.repeat(40))[0].includes('40')")
 t.evaluate("""() => {
 window.speechSynthesis.getVoices=()=>[{lang:'es-MX',localService:true}]
 window.SpeechSynthesisUtterance=class {constructor(text){this.text=text}}
 window.speechSynthesis.speak=u=>window.spoken=u.text
 }""")
 t.click('#listen')
 assert t.evaluate('window.spoken')=='El equipo revisó los datos.'
 t.click('#listen')
