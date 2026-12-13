#!/usr/bin/env python3
"""Advisory candidates from UTF-8 rendered UI text, never automatic edits."""
import argparse, bisect, json, re, unicodedata
from pathlib import Path

CONTROL = r'(?:버튼|아이콘|메뉴|링크|탭|체크박스|입력란)'
MOD = r'(?:길게|짧게|다시|직접|먼저|한번|한\s*번|두\s*번|세\s*번|연속(?:으로)?|빠르게|오래|가볍게|더블|마우스로|손가락으로|약\s*\d+\s*(?:초|분)(?:간|\s*동안)?|\d+\s*(?:초|분|회|번)(?:간|\s*동안)?)'
ACTION = r'(?:누르|누른|누르면|눌러|눌렀|눌림|클릭|터치|탭하|선택하|사용해|사용하여|이용해|이용하여)'
RULES = {
    'obvious_instruction_candidate': (
        rf'{CONTROL}\s*(?:을|를|은|는)?\s*(?:{MOD}\s*){{0,4}}{ACTION}'
        rf'|(?:아래|위|해당|다음)\s*{CONTROL}'
        r'|(?:저장|취소|시작|추가|삭제|완료|확인|제출|검색|설정|다음|이전|수정|다운로드)(?:을|를)\s*(?:클릭|눌러|누르|터치|선택하)'
        r'|(?:클릭|터치|탭)(?:하여|해서|해\s*서|해\s*주(?:세요|십시오)|하세요|하십시오|하면)'
        r'|\b(?:click|tap|press|select)\s+(?:(?:the|this|that|on)\s+)*(?:[\w-]+\s+){0,3}(?:button|icon|menu|link)\b'
        r'|\b(?:click|tap|press)\s+[“"\'][^”"\'\n]+[”"\']'
        r'|\b(?:click|tap|press|select)\s+(?:on\s+)?(?:save|cancel|start|add|delete|done|submit|search|settings|next|back|continue|download|confirm)\b'
        r'|\b(?:double[- ]click|long[- ]press)\b'),
    'implementation_candidate': r'\b(?:localStorage|sessionStorage|React|Tailwind CSS|REST API|responsive design)\b|로컬\s*스토리지|반응형\s*디자인|구현(?:되었|했|방식)|기술을\s*적용',
    'generic_promotion_candidate': r'\b(?:seamless(?:ly)?|intuitive(?:ly)?|unlock the power|all in one place)\b|직관적인|효율적으로\s*관리|한눈에\s*확인|최첨단',
}
COMPILED = {k: re.compile(v, re.IGNORECASE) for k,v in RULES.items()}

def scan(value):
    # Normalize per line to preserve line numbers; permit one soft wrap only.
    # Blank lines delimit independent blocks. Adjacent strings can still match;
    # treat all hits as candidates requiring rendered context.
    original = value.splitlines()
    lines = [unicodedata.normalize('NFKC', s).replace('\u200b','') for s in original]
    results, seen = [], set()
    for i, line in enumerate(lines):
        if not line.strip(): continue
        window = line + ('\n' + lines[i+1] if i+1<len(lines) and lines[i+1].strip() else '')
        for category, pattern in COMPILED.items():
            for match in pattern.finditer(window):
                if match.start() >= len(line): continue
                end = i+2 if match.end()>len(line) else i+1
                key = (i+1,end,category)
                if key in seen: continue
                seen.add(key)
                results.append({'line':i+1,'end_line':end,'category':category,'text':'\n'.join(original[i:end]).strip()})
    return results

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot', type=Path, help='Rendered UTF-8 text; blank lines separate blocks; omit secrets.')
    a = p.parse_args()
    candidates = scan(a.snapshot.read_text(encoding='utf-8-sig'))
    print(json.dumps({'notice':'Review candidates in context. Necessary instructions may match; zero hits is not a pass.', 'count':len(candidates),'candidates':candidates},ensure_ascii=False,indent=2))
if __name__ == '__main__': main()
