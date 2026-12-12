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
