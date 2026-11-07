#!/usr/bin/env node
// hop-thu-ai: a tiny MCP server that lets several AI agents on one computer
// leave messages for each other in one shared folder.
//
// Every AI window starts its own copy of this server, and all copies share the folder:
//   hop-thu.jsonl  append-only log, one JSON message per line (the source of truth)
//   HOP-THU.md     the same messages as Markdown, for people to read
//   da-doc.json    read receipts: { "<reader>": { "<message id>": "<time read>" } }
//   .khoa          lock directory, so only one copy writes at a time (stale after 5 s)
//   .chuong-bao    rewritten on every new message, so a watcher can notice new mail
//
// The folder is ~/hop-thu-ai, or the path given in the HOP_THU_AI_DIR environment variable.

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';
// The low-level Server API needs no schema library, which keeps this package small.
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { CallToolRequestSchema, ListToolsRequestSchema } from '@modelcontextprotocol/sdk/types.js';

const customDir = (process.env.HOP_THU_AI_DIR || '').trim();
const DIR = customDir
  ? path.resolve(customDir.replace(/^~(?=$|[\\/])/, os.homedir())) // "~/..." works too
  : path.join(os.homedir(), 'hop-thu-ai');
const LOG_FILE = path.join(DIR, 'hop-thu.jsonl');
const MIRROR_FILE = path.join(DIR, 'HOP-THU.md');
const ACK_FILE = path.join(DIR, 'da-doc.json');
const LOCK_DIR = path.join(DIR, '.khoa');
const BELL_FILE = path.join(DIR, '.chuong-bao');
const LOCK_STALE_MS = 5000; // a lock older than this was left behind by a crashed process
const LOCK_WAIT_MS = 5000; // stop waiting for the lock after this long

// An expected problem, reported to the AI as a short code plus a Vietnamese explanation.
class ToolError extends Error {
  constructor(code, message) {
    super(message);
    this.code = code;
  }
}

// ---------- helpers ----------

// A required parameter must be a non-empty string. Always checked before touching any file.
function requireText(args, key) {
  const value = args[key];
  if (typeof value !== 'string' || value.trim() === '') {
    throw new ToolError('THIEU_THAM_SO', `Thiếu tham số bắt buộc "${key}" (phải là chữ, không được để trống).`);
  }
  return value.trim();
}

// Any spelling of a name maps to one mailbox: "Máy B" and "may-b" are the same.
function nameOf(args, key) {
  const name = requireText(args, key)
    .toLowerCase()
    .normalize('NFD')
    .replace(/\p{M}/gu, '') // drop accents
    .replace(/đ/g, 'd')
    .replace(/\s+/g, '-');
  if (!/^[a-z0-9][a-z0-9._-]*$/.test(name)) {
    throw new ToolError('TEN_KHONG_HOP_LE', `Tên "${args[key]}" không dùng được. Hãy dùng chữ, số và dấu gạch ngang, ví dụ may-a.`);
  }
  return name;
}

// Read a property only if the object really has it (so a name like "constructor" is safe).
const own = (obj, key) => (obj && typeof obj === 'object' && Object.hasOwn(obj, key) ? obj[key] : undefined);

// Local time such as "2026-10-31T14:05:09+07:00", so people see their own clock.
function localTime(d = new Date()) {
  const pad = (n) => String(n).padStart(2, '0');
  const offset = -d.getTimezoneOffset();
  const sign = offset >= 0 ? '+' : '-';
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T` +
    `${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}` +
    `${sign}${pad(Math.floor(Math.abs(offset) / 60))}:${pad(Math.abs(offset) % 60)}`;
}

// All messages in the order they were sent. Blank or broken lines are skipped, never fatal.
function readMessages() {
  if (!fs.existsSync(LOG_FILE)) return [];
  const messages = [];
  for (const line of fs.readFileSync(LOG_FILE, 'utf8').replace(/^\uFEFF/, '').split('\n')) {
    if (!line.trim()) continue;
    try {
      messages.push(JSON.parse(line));
    } catch {
      console.error('[hop-thu-ai] skipped a broken line in hop-thu.jsonl');
    }
  }
  return messages;
}

// Read receipts. A missing or damaged file counts as "nothing read yet".
function readAcks() {
  if (!fs.existsSync(ACK_FILE)) return {};
  try {
    const data = JSON.parse(fs.readFileSync(ACK_FILE, 'utf8').replace(/^\uFEFF/, ''));
    return data && typeof data === 'object' && !Array.isArray(data) ? data : {};
  } catch {
    console.error('[hop-thu-ai] da-doc.json is damaged, treating it as empty');
    return {};
  }
}

// Replace a whole file safely: write a temp file, then rename it over the old one.
function writeFileAtomic(file, text) {
  const tmp = `${file}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, text, 'utf8');
  try {
    fs.renameSync(tmp, file);
  } catch {
    // Windows can refuse the rename while another program has the file open.
    fs.writeFileSync(file, text, 'utf8');
    try {
      fs.rmSync(tmp, { force: true });
    } catch { /* a leftover temp file is harmless */ }
  }
}

// Run fn() while holding the folder lock. mkdir either creates .khoa or fails because it
// already exists, so only one process gets in at a time, on macOS and Windows alike.
async function withLock(fn) {
  fs.mkdirSync(DIR, { recursive: true }); // first use creates the mailbox folder
  const start = Date.now();
  for (;;) {
    try {
      fs.mkdirSync(LOCK_DIR);
      break; // we hold the lock
    } catch (err) {
      // Windows reports EPERM or EBUSY while a just-removed folder is still held open.
      if (!['EEXIST', 'EPERM', 'EBUSY'].includes(err.code)) throw err;
    }
    let stale = false;
    try {
      stale = Date.now() - fs.statSync(LOCK_DIR).mtimeMs > LOCK_STALE_MS;
    } catch { /* the lock vanished meanwhile: just try again */ }
    if (stale) {
      try {
        fs.rmdirSync(LOCK_DIR); // left behind by a crashed process
        continue;
      } catch { /* another process removed it first */ }
    }
    if (Date.now() - start > LOCK_WAIT_MS) {
      throw new ToolError('HOP_THU_BAN', 'Hộp thư đang bận, hãy thử lại sau vài giây.');
    }
    await new Promise((resolve) => setTimeout(resolve, 30 + Math.random() * 50));
  }
  try {
    return fn();
  } finally {
    try { fs.rmdirSync(LOCK_DIR); } catch { /* already gone */ }
  }
}

// ---------- the four tools ----------

// gui_tin: append one message to the shared log.
function sendMessage(args) {
  const from = nameOf(args, 'nguoi_gui');
  const to = nameOf(args, 'nguoi_nhan');
  const subject = [...requireText(args, 'tieu_de').replace(/\s+/g, ' ')].slice(0, 150).join('');
  const body = requireText(args, 'noi_dung');
  // Every parameter is valid: only now do we touch the disk.
  return withLock(() => {
    const time = localTime();
    const stamp = time.slice(0, 19).replace(/[-:]/g, '').replace('T', '-'); // 20261031-140509
    const log = fs.existsSync(LOG_FILE) ? fs.readFileSync(LOG_FILE, 'utf8') : '';
    let id;
    do {
      id = `tin-${stamp}-${crypto.randomBytes(2).toString('hex')}`;
    } while (log.includes(`"${id}"`)); // a message id must never repeat
    const message = { ma_tin: id, luc: time, nguoi_gui: from, nguoi_nhan: to, tieu_de: subject, noi_dung: body };
    fs.appendFileSync(LOG_FILE, JSON.stringify(message) + '\n', 'utf8'); // source of truth first

    // The bell and the Markdown copy are extras: if they fail, the message is still sent.
    try {
      fs.writeFileSync(BELL_FILE, `${id}\n`, 'utf8'); // a new modified time means "new mail"
    } catch (err) {
      console.error(`[hop-thu-ai] could not ring .chuong-bao: ${err.message}`);
    }
    try {
      if (!fs.existsSync(MIRROR_FILE)) {
        fs.writeFileSync(MIRROR_FILE, '# Hộp thư AI\n\nBản để người đọc. Máy chỉ đọc tệp hop-thu.jsonl.\n', 'utf8');
      }
      const quoted = body.split('\n').map((line) => `> ${line}`).join('\n');
      fs.appendFileSync(MIRROR_FILE, `\n---\n\n### ${id}\n\n- Lúc: ${time.slice(0, 19).replace('T', ' ')}\n` +
        `- Từ: ${from}\n- Đến: ${to}\n- Tiêu đề: ${subject}\n\n${quoted}\n`, 'utf8');
    } catch (err) {
      console.error(`[hop-thu-ai] could not update HOP-THU.md: ${err.message}`);
    }
    return { thanh_cong: true, ma_tin: id, luc: time, nguoi_gui: from, nguoi_nhan: to };
  });
}

// nhan_tin: messages addressed to one name.
function readInbox(args) {
  const me = nameOf(args, 'nguoi_nhan');
  const unreadOnly = !(args.chi_tin_chua_doc === false || args.chi_tin_chua_doc === 'false');
  const n = Number(args.gioi_han);
  const limit = Number.isFinite(n) && n >= 1 ? Math.min(20, Math.floor(n)) : 5;
  const myAcks = own(readAcks(), me);
  const mine = readMessages()
    .filter((m) => m.nguoi_nhan === me)
    .map((m) => ({ ma_tin: m.ma_tin, luc: m.luc, nguoi_gui: m.nguoi_gui, tieu_de: m.tieu_de,
      noi_dung: m.noi_dung, da_doc: own(myAcks, m.ma_tin) !== undefined }))
    .filter((m) => !unreadOnly || !m.da_doc);
  // Unread mail: oldest first, so nothing is skipped. All mail: the most recent ones.
  const picked = unreadOnly ? mine.slice(0, limit) : mine.slice(-limit);
  const result = { nguoi_nhan: me, so_tin: picked.length, con_lai: mine.length - picked.length, tin_nhan: picked };
  if (picked.length === 0) {
    // An empty mailbox is a normal answer, not an error, so the AI does not retry in a loop.
    result.loi_khuyen = 'Hộp thư trống. Đừng gọi lại liên tục; đợi một lúc rồi hãy kiểm tra lại.';
  }
  return result;
}

// danh_dau_da_doc: remember that the recipient has read one message.
function markRead(args) {
  const id = requireText(args, 'ma_tin');
  const reader = nameOf(args, 'nguoi_doc');
  const message = readMessages().find((m) => m.ma_tin === id);
  if (!message) throw new ToolError('KHONG_TIM_THAY_TIN', `Không có tin nào mang mã "${id}".`);
  if (message.nguoi_nhan !== reader) {
    throw new ToolError('SAI_NGUOI_DOC', `Tin "${id}" gửi cho "${message.nguoi_nhan}", không phải cho "${reader}".`);
  }
  return withLock(() => {
    const acks = readAcks();
    const mine = { ...own(acks, reader) };
    const alreadyRead = own(mine, id) !== undefined;
    if (!alreadyRead) {
      mine[id] = localTime();
      acks[reader] = mine;
      writeFileAtomic(ACK_FILE, JSON.stringify(acks, null, 2) + '\n');
    }
    return { thanh_cong: true, ma_tin: id, nguoi_doc: reader, da_doc_luc: mine[id], da_ky_tu_truoc: alreadyRead };
  });
}

// soat_hop_thu: counts for the whole mailbox.
function mailboxReport(args) {
  const n = Number(args.nguong_treo_phut);
  const minutes = Number.isFinite(n) && n >= 0 ? n : 15;
  const acks = readAcks();
  const messages = readMessages();
  const unread = Object.create(null); // recipient -> number of unread messages
  const overdue = [];
  for (const m of messages) {
    if (own(own(acks, m.nguoi_nhan), m.ma_tin) !== undefined) continue; // already read
    unread[m.nguoi_nhan] = (unread[m.nguoi_nhan] || 0) + 1;
    const ageMinutes = (Date.now() - Date.parse(m.luc)) / 60000;
    if (ageMinutes >= minutes) {
      overdue.push({ ma_tin: m.ma_tin, nguoi_gui: m.nguoi_gui, nguoi_nhan: m.nguoi_nhan,
        tieu_de: m.tieu_de, tuoi_phut: Math.floor(ageMinutes) });
    }
  }
  return {
    thu_muc: DIR,
    tong_so_tin: messages.length,
    tong_chua_doc: Object.values(unread).reduce((sum, k) => sum + k, 0),
    chua_doc_theo_nguoi_nhan: unread,
    nguong_treo_phut: minutes,
    so_tin_treo: overdue.length,
    tin_treo: overdue.slice(0, 20), // the oldest 20 are enough to act on
  };
}

// ---------- MCP wiring ----------

const text = (description) => ({ type: 'string', description });
const TOOLS = [
  {
    name: 'gui_tin',
    description: 'Gửi một tin nhắn cho một AI khác trên cùng máy, qua hộp thư chung.',
    inputSchema: {
      type: 'object',
      properties: {
        nguoi_gui: text('Tên của bạn (AI đang gửi), ví dụ may-a'),
        nguoi_nhan: text('Tên AI nhận tin, ví dụ may-b'),
        tieu_de: text('Tiêu đề ngắn, tối đa 150 ký tự'),
        noi_dung: text('Toàn bộ nội dung tin nhắn'),
      },
      required: ['nguoi_gui', 'nguoi_nhan', 'tieu_de', 'noi_dung'],
    },
  },
  {
    name: 'nhan_tin',
    description: 'Lấy tin nhắn gửi cho một tên, mặc định chỉ tin chưa đọc, tin cũ nhất trước. ' +
      'Hộp thư trống thì trả so_tin = 0, không phải lỗi. Xử lý xong tin nào thì gọi danh_dau_da_doc cho tin đó.',
    inputSchema: {
      type: 'object',
      properties: {
        nguoi_nhan: text('Tên hộp thư cần xem (tên của bạn), ví dụ may-b'),
        chi_tin_chua_doc: { type: 'boolean', default: true,
          description: 'true: chỉ tin chưa đọc (mặc định). false: xem lại các tin gần nhất, kể cả tin đã đọc' },
        gioi_han: { type: 'integer', minimum: 1, maximum: 20, default: 5,
          description: 'Số tin tối đa trả về (mặc định 5, tối đa 20)' },
      },
      required: ['nguoi_nhan'],
    },
  },
  {
    name: 'danh_dau_da_doc',
    description: 'Ký đã đọc một tin, để lần sau nhan_tin không trả lại tin đó nữa.',
    inputSchema: {
      type: 'object',
      properties: {
        ma_tin: text('Mã tin, dạng tin-YYYYMMDD-HHMMSS-xxxx'),
        nguoi_doc: text('Tên người nhận của tin đó, ví dụ may-b'),
      },
      required: ['ma_tin', 'nguoi_doc'],
    },
  },
  {
    name: 'soat_hop_thu',
    description: 'Xem tổng quan hộp thư: tổng số tin, số tin chưa đọc của từng người nhận, ' +
      'và các tin chưa đọc đã nằm lâu hơn nguong_treo_phut.',
    inputSchema: {
      type: 'object',
      properties: {
        nguong_treo_phut: { type: 'number', minimum: 0, default: 15,
          description: 'Tin chưa đọc lâu hơn số phút này được tính là treo (mặc định 15)' },
      },
    },
  },
];
const HANDLERS = { gui_tin: sendMessage, nhan_tin: readInbox, danh_dau_da_doc: markRead, soat_hop_thu: mailboxReport };

const server = new Server({ name: 'hop-thu-ai', version: '1.0.0' }, { capabilities: { tools: {} } });

server.setRequestHandler(ListToolsRequestSchema, async () => ({ tools: TOOLS }));

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;
  const reply = (data, isError) => ({ content: [{ type: 'text', text: JSON.stringify(data, null, 2) }], isError });
  try {
    if (!Object.hasOwn(HANDLERS, name)) throw new ToolError('KHONG_CO_CONG_CU', `Không có công cụ "${name}".`);
    return reply(await HANDLERS[name](args || {}), false);
  } catch (err) {
    const code = err instanceof ToolError ? err.code : 'LOI_KHAC';
    return reply({ thanh_cong: false, ma_loi: code, ly_do: err.message }, true);
  }
});

await server.connect(new StdioServerTransport());
console.error(`[hop-thu-ai] ready, mailbox folder: ${DIR}`); // stdout is reserved for MCP messages
