/* Add a 'Reference library' sheet + refreshed 'Review gates' to Zenith-Master.xlsx.
   Run:  "$ABACUSAI_BOT_NODE" Zenith/Fit/tools/build_master_xlsx.cjs */
const fs = require('fs'), path = require('path');
const Excel = require('exceljs');
const ROOT = path.resolve(__dirname, '..', '..', '..');
const FIT = path.join(ROOT, 'Zenith', 'Fit');
const FILE = path.join(FIT, 'Zenith-Master.xlsx');
const CLS = JSON.parse(fs.readFileSync(path.join(FIT, 'evidence', 'refthumbs', 'classification.json'), 'utf8'));
const MAN = JSON.parse(fs.readFileSync(path.join(FIT, 'evidence', 'refthumbs', 'manifest.json'), 'utf8'));
const THUMBS = path.join(FIT, 'evidence', 'refthumbs', 'small');

const HEAD = 'FF112637', SUB = 'FF147D80', ROW_A = 'FFEDF4F5', ROW_B = 'FFF9FBFC', INK = 'FF173347';

function styleSheet(s, widths, title) {
  widths.forEach((v, i) => { s.getColumn(i + 1).width = v; });
  s.mergeCells(1, 1, 1, widths.length);
  s.getCell('A1').value = title;
  s.eachRow((r, i) => {
    r.height = i === 1 ? 37 : i === 2 ? 26 : 54;
    r.eachCell(c => {
      c.font = { name: 'Calibri', size: i === 1 ? 16 : 11, bold: i < 3 || c.col === 1, color: { argb: i < 3 ? 'FFFFFFFF' : INK } };
      c.alignment = { vertical: 'middle', indent: 1, wrapText: true };
      c.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: i === 1 ? HEAD : i === 2 ? SUB : (i % 2 ? ROW_A : ROW_B) } };
    });
  });
}

(async () => {
  const w = new Excel.Workbook();
  await w.xlsx.readFile(FILE);

  // ---- refresh Review gates wording (delegated review)
  const g = w.getWorksheet('Review gates');
  g.eachRow((row) => {
    const v = row.getCell(4).value;
    if (typeof v === 'string' && v.indexOf('User must approve') >= 0) row.getCell(4).value = 'Delegated review — fresh independent AI verifies against S0-A/S0-B; user ratifies.';
  });

  // ---- new sheet: Reference library
  const name = 'Reference library';
  if (w.getWorksheet(name)) w.removeWorksheet(w.getWorksheet(name).id);
  const s = w.addWorksheet(name, { views: [{ state: 'frozen', ySplit: 2, showGridLines: false }] });
  styleSheet(s, [7, 46, 20, 14, 52, 34, 46], 'ZENITH    /    05     Reference library     •     IMAGES REF, all 54 files classified');
  s.addRow(['ID', 'File', 'Use', 'Category', 'Subject', 'Style', 'Stage notes']);
  for (const c of CLS) {
    const r = s.addRow([c.id, c.orig, c.use, c.category, c.subject, c.style, c.stage_notes || '']);
    r.height = 96;
    r.eachCell(cc => { cc.font = { name: 'Calibri', size: 10, color: { argb: INK } }; cc.alignment = { vertical: 'middle', wrapText: true, indent: 1 }; });
  }
  s.autoFilter = { from: 'A2', to: 'G' + (CLS.length + 2) };
  CLS.forEach((c, i) => {
    const t = path.join(THUMBS, c.id + '.jpg');
    if (!fs.existsSync(t)) return;
    const id = w.addImage({ filename: t, extension: 'jpeg' });
    s.addImage(id, { tl: { col: 0.05, row: i + 2 + 0.05 }, ext: { width: 64, height: 64 }, editAs: 'oneCell' });
  });

  await w.xlsx.writeFile(FILE);
  const q = new Excel.Workbook();
  await q.xlsx.readFile(FILE);
  console.log(q.worksheets.map(x => [x.name, x.rowCount, x.getImages().length]));
})();
