import importlib.util, unittest, tempfile, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('scanner', ROOT/'skills/production-ux/scripts/scan_copy.py')
scanner=importlib.util.module_from_spec(spec); spec.loader.exec_module(scanner)
POS=['버튼을 눌러','버튼을 누르세요','버튼을 누른 후','버튼을 눌러서 시작','버튼을 누르면','버튼을 눌렀을 때','버튼을 눌러 주세요','버튼을 눌러주세요','버튼을 클릭하세요','버튼을 터치해 주세요','아이콘을 눌러','메뉴를 선택하세요','탭을 눌러','링크를 클릭','아래 버튼','위 입력란','저장 버튼을 눌러 저장하세요','시작 버튼을 3초간 누르세요','버튼 을 눌러','버튼을\t눌러','Click the button','Click the Save button','Tap this icon','Press the reset button','Click on the link','Tap “Save”','CLICK THE BUTTON','Press this menu button']
NEG=['저장','취소','학습 기록','저장 완료','과목 선택','버튼 색상','아이콘 크기','설정 메뉴','Save','Cancel','Network error','연결이 끊겼습니다. 다시 시도하세요.']
POS += ['버튼을 길게 눌러','버튼을 두 번 눌러','버튼을 다시 눌러','버튼을 직접 누르세요','버튼을 한 번 클릭하세요','저장을 클릭하세요','저장 버튼을 사용해 저장하세요','클릭하여 시작하세요','Click Save','Tap Save to save','버튼을\n눌러','버튼을 약 5초 동안 눌러','버튼을 먼저 다시 눌러','버튼을 2회 클릭','Double-click','Long-press','저장 버튼을\u200b눌러','버튼을 눌렀을 때']
NEG += ['저장 버튼 색상','클릭 수','터치 영역','다시 시도','저장 버튼','Save changes','Button size','버튼을\n\n눌러']
class CoreTests(unittest.TestCase):
    def test_positive(self):
        for s in POS:
            with self.subTest(s=s): self.assertTrue(any(x['category']=='obvious_instruction_candidate' for x in scanner.scan(s)))
    def test_negative(self):
        for s in NEG:
            with self.subTest(s=s): self.assertEqual(scanner.scan(s),[])
    def test_contextual_candidate_not_verdict(self):
        self.assertTrue(scanner.scan('초기화하려면 전원 버튼을 누르세요.'))
    def test_line_ranges(self):
        hits=scanner.scan('제목\n버튼을\n눌러\n저장')
        self.assertEqual((hits[0]['line'],hits[0]['end_line']),(2,3))
    def test_context_examples(self):
        for s in ['전원 버튼을 5초간 눌러 초기화하세요','저장 버튼을 눌러도 저장되지 않습니다','React 개발자 도구']:
            self.assertTrue(scanner.scan(s))
    def test_shared_gate(self):
        files=[ROOT/'UNIVERSAL-PROMPT.md', *ROOT.glob('skills/*/SKILL.md')]
        gates=[p.read_text().split('## Shared completion gate')[1] for p in files]
        self.assertEqual(len(files),3); self.assertEqual(len(set(gates)),1)
        self.assertLess((ROOT/'UNIVERSAL-PROMPT.md').stat().st_size,8000)
    def test_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            cmd=[sys.executable,str(ROOT/'install.py'),'--project',tmp,'--agent','claude']
            subprocess.run(cmd+['--dry-run'],check=True,capture_output=True)
            dest=Path(tmp)/'.claude/skills'; self.assertFalse(dest.exists())
            subprocess.run(cmd,check=True,capture_output=True)
            self.assertEqual({p.name for p in dest.iterdir()},{'production-ui','production-ux'})
            subprocess.run(cmd,check=True,capture_output=True)
            cache=dest/'production-ux/scripts/__pycache__'; cache.mkdir(); (cache/'scan_copy.cpython-311.pyc').write_bytes(b'cache')
            subprocess.run(cmd,check=True,capture_output=True)
            self.assertFalse(any(p.suffix=='.pyc' for p in (dest/'production-ui').rglob('*')))
            p=dest/'production-ui/SKILL.md'; p.write_text('custom')
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2)
            self.assertEqual(p.read_text(),'custom')
    def test_source_cache_excluded_and_all(self):
        with tempfile.TemporaryDirectory() as tmp:
            sourcecache=ROOT/'skills/production-ux/scripts/__pycache__'
            sourcecache.mkdir(exist_ok=True); (sourcecache/'test-synthetic.pyc').write_bytes(b'cache')
            try:
                cmd=[sys.executable,str(ROOT/'install.py'),'--project',tmp,'--agent','all','--only','production-ux']
                subprocess.run(cmd,check=True,capture_output=True)
                for base in ['.agents','.claude']:
                    d=Path(tmp)/base/'skills'; self.assertEqual([p.name for p in d.iterdir()],['production-ux']); self.assertFalse(list(d.rglob('*.pyc')))
                subprocess.run(cmd,check=True,capture_output=True)
            finally:
                (sourcecache/'test-synthetic.pyc').unlink()
    def test_installer_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)/'.claude/skills/production-ui'; d.mkdir(parents=True); (d/'SKILL.md').write_text('custom')
            cmd=[sys.executable,str(ROOT/'install.py'),'--project',tmp,'--agent','all']
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2)
            self.assertFalse((Path(tmp)/'.agents').exists()); self.assertEqual((d/'SKILL.md').read_text(),'custom')
if __name__=='__main__': unittest.main(verbosity=2)
