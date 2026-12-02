import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

vm.runInThisContext(readFileSync(new URL('../quick-preview-extension/core.js', import.meta.url), 'utf8'));
vm.runInThisContext(readFileSync(new URL('../quick-preview-extension/i18n.js', import.meta.url), 'utf8'));
const { findIds, idFromLink, safeLink, safeImage, formatYen, compareVersions, siteKey } = globalThis.DLookQP;

test('work codes are found only as standalone tokens', () => {
  assert.deepEqual(findIds('看 rj01735938 和BJ123456，还有RJ12345（太短）').map(item => item.id), ['RJ01735938', 'BJ123456']);
  assert.deepEqual(findIds('xRJ01735938 RJ017359381234 VJ01000000x').map(item => item.id), ['VJ01000000']);
  assert.deepEqual(findIds('(RJ123456)').map(({ index, length }) => [index, length]), [[1, 8]]);
});

test('DLsite links yield ids, other hosts do not', () => {
  assert.equal(idFromLink('https://www.dlsite.com/maniax/work/=/product_id/RJ01735938.html'), 'RJ01735938');
  assert.equal(idFromLink('https://www.dlsite.com/home/announce/=/product_id/rj123456.html/?x=1'), 'RJ123456');
  assert.equal(idFromLink('https://evil.example/maniax/work/=/product_id/RJ01735938.html'), null);
  assert.equal(idFromLink('not a url'), null);
});

test('card links and images are restricted to known hosts', () => {
  assert.ok(safeLink('https://dlaf.jp/home/dlaf/=/aid/DL00k/url/x'));
  assert.ok(safeLink('https://www.dlsite.com/home/work/=/product_id/RJ1.html'));
  for (const value of ['javascript:alert(1)', 'http://www.dlsite.com/', 'https://dlaf.jp.evil.example/', null]) assert.equal(safeLink(value), null);
  assert.ok(safeImage('https://dlook.site/api/covers?url=x'));
  assert.ok(safeImage('https://img.dlsite.jp/a.jpg'));
  assert.equal(safeImage('https://evil.example/a.jpg'), null);
});

test('formatting and version helpers', () => {
  assert.equal(formatYen(1540), '¥1,540');
  assert.equal(formatYen(null), null);
  assert.equal(compareVersions('0.2.0', '0.1.9'), 1);
  assert.equal(compareVersions('quick-preview-v0.1.0', '0.1'), 0);
  assert.equal(compareVersions('0.1.0', '0.1.1'), -1);
  assert.equal(siteKey('WWW.Example.com'), 'example.com');
});

test('every language has the same message keys and placeholders', () => {
  const { MESSAGES, LANGUAGES, resolve, translator } = globalThis.DLookQPI18n;
  const keys = Object.keys(MESSAGES.en).sort();
  assert.deepEqual(LANGUAGES.map(([code]) => code).sort(), Object.keys(MESSAGES).sort());
  for (const [language, table] of Object.entries(MESSAGES)) {
    assert.deepEqual(Object.keys(table).sort(), keys, language);
    for (const key of keys) assert.deepEqual(table[key].match(/\$\d/g), MESSAGES.en[key].match(/\$\d/g), `${language}.${key}`);
  }
  assert.equal(resolve('auto', 'zh-TW'), 'zh-CN');
  assert.equal(resolve('auto', 'fr-FR'), 'en');
  assert.equal(resolve('th', 'ja'), 'th');
  assert.equal(translator('ko')('cardNotFound', 'RJ1'), 'RJ1은(는) 아직 DLook에 없습니다');
});
