// Render the five guides to A4 PDF with real per-page header/footer via CDP.
const puppeteer = require('/workspace/node_modules/puppeteer-core');
const fs = require('fs');
const logo = fs.readFileSync('/tmp/logo56.b64', 'utf8').trim();

const B = 'https://newtech202643562.github.io/et-guides/';
const DOCS = [
  ['01-home.pdf', '', 'الصفحة الرئيسية'],
  ['02-cyber.pdf', 'cyber/', 'دليل الأمن السيبراني'],
  ['03-twofa.pdf', 'twofa/', 'دليل المصادقة الثنائية'],
  ['04-ai.pdf', 'ai/', 'دليل الذكاء الاصطناعي'],
  ['05-tools.pdf', 'tools/', 'جدول الأدوات الموحد'],
];

const fixCss = `
.print-head,.print-foot{display:none!important}
.hero{padding:0!important;min-height:0!important;background:#fff!important;border-bottom:1px solid #ccc!important;margin:0 0 6pt!important}
.hero-in{display:block!important;padding:0 0 6pt!important;gap:0!important}
.hero-art{display:none!important}
.layout{padding-block:0!important;display:block!important}
.site-foot{display:none!important}
`;

const head = (title) => `
<div style="width:100%;box-sizing:border-box;padding:0 12mm;font-family:'DejaVu Sans',Arial,sans-serif;direction:rtl;-webkit-print-color-adjust:exact;">
 <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;font-size:7.6pt;color:#555;border-bottom:.5pt solid #c9d6d2;padding-bottom:1.2mm;">
   <span style="display:flex;align-items:center;gap:1.2mm;">
     <img src="data:image/png;base64,${logo}" style="width:3.6mm;height:3.6mm;border-radius:50%;">
     <b style="color:#0d6e5a;font-size:7.8pt;">أدلة التكنولوجيون المصريون</b>
   </span>
   <span style="color:#666;">${title} &middot; egyptiantechnologists.com</span>
 </div>
</div>`;

const foot = (title) => `
<div style="width:100%;box-sizing:border-box;padding:0 12mm;font-family:'DejaVu Sans',Arial,sans-serif;direction:rtl;-webkit-print-color-adjust:exact;">
 <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;font-size:7.4pt;color:#666;border-top:.5pt solid #c9d6d2;padding-top:1.2mm;">
   <span>صفحة <span class="pageNumber"></span> من <span class="totalPages"></span></span>
   <span>${title}</span>
 </div>
</div>`;

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: 'new',
    args: ['--allow-file-access-from-files','--no-sandbox', '--disable-gpu', '--font-render-hinting=none', '--lang=ar'],
  });
  for (const [file, path, title] of DOCS) {
    const page = await browser.newPage();
    await page.setViewport({ width: 1100, height: 1400, deviceScaleFactor: 1 });
    await page.goto(B + path + '?cb=pp3', { waitUntil: 'networkidle0', timeout: 90000 });
    await page.evaluate(() => {
      // open every accordion so printed output is complete
      document.querySelectorAll('details').forEach(d => d.open = true);
      document.querySelectorAll('[hidden]').forEach(el => { if (el.tagName !== 'TEMPLATE') el.removeAttribute('hidden'); });
      document.fonts && document.fonts.ready;
    });
    await page.addStyleTag({ content: fixCss });
    await new Promise(r => setTimeout(r, 900));
    await page.pdf({
      path: '/workspace/et-guides/dist/' + file,
      format: 'A4',
      printBackground: true,
      preferCSSPageSize: true,
      displayHeaderFooter: true,
      headerTemplate: head(title),
      footerTemplate: foot(title),
      margin: { top: '19mm', bottom: '15mm', left: '12mm', right: '12mm' },
      timeout: 120000,
    });
    const st = fs.statSync('/workspace/et-guides/dist/' + file);
    console.log(file, st.size);
    await page.close();
  }
  await browser.close();
})();
