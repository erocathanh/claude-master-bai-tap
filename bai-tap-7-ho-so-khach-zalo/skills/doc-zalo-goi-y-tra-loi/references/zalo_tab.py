#!/usr/bin/env python3
"""One Zalo web tab for every Claude session on this machine.

chat.zalo.me works in one tab at a time, and the tab opened LAST wins without asking: the tab that was working goes
dark with "Bạn đang mở Zalo trên một Tab khác hoặc không sử dụng Zalo quá lâu" (measured 28/12/2026). So a session asks
for the place here before it opens the tab, and gives it back after it closed the tab. A forgotten place expires.

A tab nobody registered (usually the owner's own) is seen without disturbing it from a page of the same site that runs
none of Zalo's code: open https://chat.zalo.me/robots.txt and read localStorage.getItem('sh_singleton_web_app').
A value means a Zalo tab is alive in this browser, null means none; closing that tab removes the value.

  zalo_tab.py take   --who <seat> [--why "<work>"] [--minutes 10]   before opening Zalo, and again to stay longer
  zalo_tab.py occupied --who <seat> [--ordered]                     a Zalo tab nobody registered is alive: go on or give way
  zalo_tab.py free                                                  after the tab is closed
  zalo_tab.py who                                                   who holds the place now
  zalo_tab.py --self-test                                           needs no Zalo, touches no real state

exit codes: 0 go on - 2 wrong call - 3 another session holds the place - 4 give way this time
state: ~/.claude/run/zalo-tab.json (override with ZALO_TAB_STATE for tests). Standard library only, Python 3.9 or later.
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time

STATE = pathlib.Path(os.environ.get('ZALO_TAB_STATE') or pathlib.Path.home() / '.claude' / 'run' / 'zalo-tab.json')
MAX_MINUTES = 30        # a longer stay asks again
GIVE_WAY_TIMES = 2      # scheduled work gives way this often to a tab nobody registered (usually the owner's own)
GIVE_WAY_WINDOW = 3600  # seconds in which those times are counted
TEST_PAUSE = float(os.environ.get('ZALO_TAB_TEST_PAUSE') or 0)   # self-test only: widens the gap between reading and writing


class Guard:
    """mkdir is atomic on macOS, Linux and Windows. Held only while the small state file is read and written."""

    def __init__(self):
        self.path = STATE.with_name(STATE.name + '.guard')

    def __enter__(self):
        STATE.parent.mkdir(parents=True, exist_ok=True)
        for _ in range(400):
            try:
                self.path.mkdir()
                return self
            except FileExistsError:
                try:
                    if time.time() - self.path.stat().st_mtime > 10:   # its owner died between two lines
                        self.path.rmdir()
                        continue
                except OSError:
                    pass
                time.sleep(0.02)
        sys.exit('zalo_tab: không vào được tệp giữ chỗ, thử lại sau vài giây')

    def __exit__(self, *_):
        try:
            self.path.rmdir()
        except OSError:
            pass


def read():
    try:
        d = json.loads(STATE.read_text(encoding='utf-8'))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def write(d):
    tmp = STATE.with_name(f'{STATE.name}.{os.getpid()}.tmp')
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    os.replace(tmp, STATE)


def clock(t):
    return time.strftime('%H:%M', time.localtime(t))


def held_by_other(d, me):
    h = d.get('holder') or {}
    return h if h and h.get('session') != me and h.get('until', 0) > time.time() else None


def refuse(h):
    print(f'ĐANG CÓ NGƯỜI GIỮ: {h.get("who")} từ {clock(h.get("since", 0))} tới {clock(h.get("until", 0))}, việc: {h.get("why") or "không ghi"}.')
    print('Không mở Zalo: mở lên là phiên đó bị ngắt giữa chừng. Cần đọc hay gửi thì nhắn phiên đó làm giúp, hoặc chờ hết giờ trên.')
    return 3


def take(a, me):
    if not 1 <= a.minutes <= MAX_MINUTES:
        print(f'--minutes từ 1 tới {MAX_MINUTES}')
        return 2
    with Guard():
        d = read()
        time.sleep(TEST_PAUSE)
        h = held_by_other(d, me)
        if h:
            return refuse(h)
        old, now = d.get('holder') or {}, time.time()
        mine = old.get('session') == me and old.get('until', 0) > now
        d['holder'] = {'session': me, 'who': a.who, 'why': a.why or (old.get('why') if mine else ''), 'since': old.get('since') if mine else now, 'until': now + a.minutes * 60}
        write(d)
    if old and not mine and old.get('session') != me:
        print(f'Chỗ cũ của {old.get("who")} hết hạn lúc {clock(old.get("until", 0))}, chưa trả.')
    print(f'ĐƯỢC GIỮ tới {clock(now + a.minutes * 60)}. Cần lâu hơn thì chạy lại take. Xong thì đóng tab Zalo rồi chạy free.')
    return 0


def occupied(a, me):
    with Guard():
        d = read()
        h = held_by_other(d, me)
        if h:
            return refuse(h)
        if (d.get('holder') or {}).get('session') != me:
            print('Bạn chưa xin chỗ: đóng tab Zalo của mình, chạy take trước.')
            return 3
        now = time.time()
        gave = [t for t in d.get('gave_way', []) if now - t < GIVE_WAY_WINDOW]
        go = a.ordered or len(gave) >= GIVE_WAY_TIMES
        d['gave_way'] = [] if go else gave + [now]
        if not go:
            d.pop('holder', None)
        write(d)
    if go:
        print('ĐƯỢC MỞ: ' + ('chủ vừa ra lệnh việc này.' if a.ordered else f'đã nhường {GIVE_WAY_TIMES} lần trong một giờ, tab kia nhiều khả năng bị bỏ quên.') + ' Tab kia sẽ hiện nút «Kích hoạt», ai cần thì bấm để lấy lại.')
        return 0
    print('NHƯỜNG: có một tab Zalo không xin chỗ, thường là chủ đang tự nhắn. Không mở Zalo, đóng tab của mình, thử lại sau 15 phút. Chỗ đã trả.')
    return 4


def free(_, me):
    with Guard():
        d = read()
        h = held_by_other(d, me)
        if h:
            return refuse(h)
        if d.pop('holder', None):
            write(d)
    print('ĐÃ TRẢ CHỖ.')
    return 0


def who(_, me):
    d = read()
    h = held_by_other(d, me)
    if h:
        return refuse(h)
    mine = d.get('holder') or {}
    live = mine.get('session') == me and mine.get('until', 0) > time.time()
    print(f'Phiên này đang giữ tới {clock(mine["until"])}.' if live else 'TRỐNG: chưa ai giữ.')
    return 0


def self_test():
    bad = []
    with tempfile.TemporaryDirectory() as t:
        state = pathlib.Path(t) / 'run' / 'zalo-tab.json'

        def run(session, *args, pause=''):
            env = dict(os.environ, ZALO_TAB_STATE=str(state), CLAUDE_CODE_SESSION_ID=session, ZALO_TAB_TEST_PAUSE=pause)
            if not session:
                env.pop('CLAUDE_CODE_SESSION_ID')
            return subprocess.Popen([sys.executable, '-I', __file__, *args], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')

        def check(name, session, args, code, words=''):
            p = run(session, *args)
            out = p.communicate()[0]
            ok = p.returncode == code and words in out
            print(('đạt  ' if ok else 'HỎNG ') + name)
            if not ok:
                bad.append(name)
                print('     mã', p.returncode, 'cần', code, '|', out.strip()[:300])

        def edit(**kw):
            d = json.loads(state.read_text(encoding='utf-8'))
            d['holder'].update(kw)
            state.write_text(json.dumps(d), encoding='utf-8')

        T = ['take', '--who']
        check('chưa ai giữ thì xin được', 'A', T + ['ghe-a', '--why', 'đọc tin'], 0, 'ĐƯỢC GIỮ')
        check('người thứ hai bị chặn, thấy tên và việc người giữ', 'B', T + ['ghe-b'], 3, 'ghe-a')
        check('người thứ hai không được mở, kể cả khi có lệnh', 'B', ['occupied', '--who', 'ghe-b', '--ordered'], 3, 'Không mở Zalo')
        check('người thứ hai không trả chỗ hộ được', 'B', ['free'], 3, 'ĐANG CÓ NGƯỜI GIỮ')
        check('chính chủ xin thêm giờ được', 'A', T + ['ghe-a', '--minutes', '20'], 0, 'ĐƯỢC GIỮ')
        check('trả chỗ', 'A', ['free'], 0, 'ĐÃ TRẢ')
        check('trả rồi thì người khác xin được', 'B', T + ['ghe-b'], 0, 'ĐƯỢC GIỮ')
        edit(until=time.time() - 1)
        check('quên trả, hết hạn thì người khác lấy được', 'C', T + ['ghe-c'], 0, 'chưa trả')
        check('việc theo lịch gặp tab lạ thì nhường lần một', 'C', ['occupied', '--who', 'ghe-c'], 4, 'NHƯỜNG')
        check('nhường xong là chỗ trống', 'D', ['who'], 0, 'TRỐNG')
        check('chưa xin chỗ thì không được mở', 'C', ['occupied', '--who', 'ghe-c'], 3, 'chưa xin chỗ')
        check('xin lại', 'C', T + ['ghe-c'], 0, 'ĐƯỢC GIỮ')
        check('nhường lần hai', 'C', ['occupied', '--who', 'ghe-c'], 4, 'NHƯỜNG')
        check('xin lại lần nữa', 'C', T + ['ghe-c'], 0, 'ĐƯỢC GIỮ')
        check('lần ba thì được mở', 'C', ['occupied', '--who', 'ghe-c'], 0, 'ĐƯỢC MỞ')
        check('chủ ra lệnh thì được mở ngay', 'C', ['occupied', '--who', 'ghe-c', '--ordered'], 0, 'chủ vừa ra lệnh')
        check('giờ quá dài thì từ chối', 'C', T + ['ghe-c', '--minutes', '90'], 2)
        check('không biết phiên nào thì từ chối', '', T + ['ghe-x'], 2, 'CLAUDE_CODE_SESSION_ID')
        state.write_text('{hỏng', encoding='utf-8')
        check('tệp giữ chỗ hỏng thì coi như trống', 'A', T + ['ghe-a'], 0, 'ĐƯỢC GIỮ')
        check('trả chỗ lần cuối', 'A', ['free'], 0)
        crowd = [run(f'S{i}', *T, f'ghe-{i}', pause='0.15') for i in range(16)]
        codes = [p.communicate() and p.returncode for p in crowd]
        ok = codes.count(0) == 1 and codes.count(3) == 15
        print(('đạt  ' if ok else 'HỎNG ') + 'mười sáu phiên xin cùng lúc, đúng một phiên được')
        bad += [] if ok else ['crowd']
    print('TỰ KIỂM: ĐẠT' if not bad else f'TỰ KIỂM: {len(bad)} HỎNG')
    return 1 if bad else 0


def main():
    for stream in (sys.stdout, sys.stderr):   # a Windows console is not UTF-8 by default and would stop at the first Vietnamese letter
        stream.reconfigure(encoding='utf-8', errors='replace')
    if sys.argv[1:] == ['--self-test']:
        return self_test()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('command', choices=['take', 'occupied', 'free', 'who'])
    p.add_argument('--who', default='')
    p.add_argument('--why', default='')
    p.add_argument('--minutes', type=int, default=10)
    p.add_argument('--ordered', action='store_true', help='the owner asked for this work in this very session')
    a = p.parse_args()
    me = os.environ.get('CLAUDE_CODE_SESSION_ID', '')
    if not me:
        print('Không thấy CLAUDE_CODE_SESSION_ID: chạy lệnh này trong phiên Claude, không chạy ngoài.')
        return 2
    if a.command in ('take', 'occupied') and not a.who:
        print('Thiếu --who <tên ghế>.')
        return 2
    return {'take': take, 'occupied': occupied, 'free': free, 'who': who}[a.command](a, me)


if __name__ == '__main__':
    sys.exit(main())
