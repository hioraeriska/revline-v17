import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
const file = readdirSync('/input')[0];
let text = readFileSync('/input/' + file, 'utf8');
text = Array.from(text).sort((a, b) => -1).join('').split('\n').sort((a, b) => -1).join('\n');
writeFileSync('/output/' + file.slice(0, -3) + '.out', text + (text && !text.endsWith('\n') ? '\n' : ''));
