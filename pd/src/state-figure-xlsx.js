/**
 * 行の並びを、エクセルのファイル（.xlsx）のバイト列にする（2027-01-02・#304）。Smaply の取り込みは、説明と違って CSV を断るため。
 * 書式は付けず、字のマスだけの一枚の表。中身は XML を ZIP に入れたもので、圧縮はしない。外の部品は使わない。
 */
const bytes = s => new TextEncoder().encode(s);
/** XML の字にする。XML に置けない字は除く */
export const xml = s => String(s ?? '').replace(/[^\t\n\r\u0020-\uD7FF\uE000-\uFFFD\u{10000}-\u{10FFFF}]/gu, '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');

const TABLE = Uint32Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xEDB88320 ^ (n >>> 1) : n >>> 1; return n; });
const crc32 = b => { let c = -1; for (const x of b) c = TABLE[(c ^ x) & 255] ^ (c >>> 8); return ~c >>> 0; };

/** [名, 字] の並びを ZIP にする。日付は、中身が同じなら同じファイルになるよう、1980-01-01 に決める */
function zip(files) {
  const body = [], list = [];
  let at = 0;
  for (const [name, text] of files) {
    const n = bytes(name), b = bytes(text), info = new DataView(new ArrayBuffer(26));
    info.setUint16(0, 20, true); info.setUint16(2, 0x0800, true); info.setUint16(8, 33, true);   // 版 2.0・名前は UTF-8・圧縮なし・1980-01-01
    info.setUint32(10, crc32(b), true); info.setUint32(14, b.length, true); info.setUint32(18, b.length, true); info.setUint16(22, n.length, true);
    const same = new Uint8Array(info.buffer), tail = new DataView(new ArrayBuffer(14));
    tail.setUint32(10, at, true);
    body.push(Uint8Array.of(0x50, 0x4B, 3, 4), same, n, b);
    list.push(Uint8Array.of(0x50, 0x4B, 1, 2, 20, 0), same, new Uint8Array(tail.buffer), n);
    at += 30 + n.length + b.length;
  }
  const size = list.reduce((a, p) => a + p.length, 0), end = new DataView(new ArrayBuffer(22));
  end.setUint32(0, 0x06054B50, true); end.setUint16(8, files.length, true); end.setUint16(10, files.length, true); end.setUint32(12, size, true); end.setUint32(16, at, true);
  const all = [...body, ...list, new Uint8Array(end.buffer)], out = new Uint8Array(at + size + 22);
  let p = 0;
  for (const b of all) { out.set(b, p); p += b.length; }
  return out;
}

const column = i => (i >= 26 ? column(Math.floor(i / 26) - 1) : '') + String.fromCharCode(65 + i % 26);

export function xlsx(rows, sheet) {
  const HEAD = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n', MAIN = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main';
  const REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships', PACK = 'http://schemas.openxmlformats.org/package/2006', TYPE = 'application/vnd.openxmlformats-officedocument.spreadsheetml';
  const words = [], index = new Map(), id = s => index.get(s) ?? (index.set(s, words.length), words.push(s) - 1);
  let used = 0;
  const data = rows.map((r, y) => `<row r="${y + 1}">${r.map((v, x) => (String(v ?? '') === '' ? '' : (used++, `<c r="${column(x)}${y + 1}" t="s"><v>${id(String(v))}</v></c>`))).join('')}</row>`).join('');
  return zip([
    ['[Content_Types].xml', `${HEAD}<Types xmlns="${PACK}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${TYPE}.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${TYPE}.worksheet+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="${TYPE}.sharedStrings+xml"/></Types>`],
    ['_rels/.rels', `${HEAD}<Relationships xmlns="${PACK}/relationships"><Relationship Id="rId1" Type="${REL}/officeDocument" Target="xl/workbook.xml"/></Relationships>`],
    ['xl/workbook.xml', `${HEAD}<workbook xmlns="${MAIN}" xmlns:r="${REL}"><sheets><sheet name="${xml(sheet)}" sheetId="1" r:id="rId1"/></sheets></workbook>`],
    ['xl/_rels/workbook.xml.rels', `${HEAD}<Relationships xmlns="${PACK}/relationships"><Relationship Id="rId1" Type="${REL}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${REL}/sharedStrings" Target="sharedStrings.xml"/></Relationships>`],
    ['xl/worksheets/sheet1.xml', `${HEAD}<worksheet xmlns="${MAIN}"><sheetData>${data}</sheetData></worksheet>`],
    ['xl/sharedStrings.xml', `${HEAD}<sst xmlns="${MAIN}" count="${used}" uniqueCount="${words.length}">${words.map(s => `<si><t xml:space="preserve">${xml(s)}</t></si>`).join('')}</sst>`],
  ]);
}
