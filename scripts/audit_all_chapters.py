import re
from pathlib import Path
from new_humanizer.validation.detector_surrogate import LocalTurnitinSurrogate

def audit():
    surrogate = LocalTurnitinSurrogate()
    text = Path('report/IML310-INTERN-REPORT.md').read_text(encoding='utf-8')

    chapters = {
        'Chapter 1': re.search(r'# 1\.0 INTRODUCTION.*?(?=# 2\.0|\Z)', text, re.DOTALL),
        'Chapter 2': re.search(r'# 2\.0 ORGANIZATIONAL INFORMATION.*?(?=# 3\.0|\Z)', text, re.DOTALL),
        'Chapter 3': re.search(r'# 3\.0 INDUSTRIAL TRAINING ACTIVITIES.*?(?=# 4\.0|\Z)', text, re.DOTALL),
        'Chapter 4': re.search(r'# 4\.0 LEARNING OUTCOMES AND ACHIEVEMENTS.*?(?=# 5\.0|\Z)', text, re.DOTALL),
        'Chapter 5': re.search(r'# 5\.0 RECOMMENDATIONS AND CONCLUSION.*?(?=# REFERENCES|\Z)', text, re.DOTALL),
    }

    all_passed = True
    for name, match in chapters.items():
        if not match:
            print(f"{name}: NOT FOUND")
            all_passed = False
            continue
        ch_text = match.group(0)
        
        # Check colons, semicolons, square brackets, em dashes in body paragraphs
        lines = ch_text.splitlines()
        punc_issues = []
        prose_lines = []
        for line_no, line in enumerate(lines, 1):
            l = line.strip()
            if not l:
                continue
            if l.startswith('#') or l.startswith('|') or l.startswith('![') or l.startswith('*Figure') or l.startswith('Table ') or l.startswith('*Table'):
                continue
            prose_lines.append(l)
            
            # check colons
            clean_l = re.sub(r'https?://\S+', '', l)
            if ':' in clean_l:
                punc_issues.append((line_no, "COLON", l[:80]))
            if ';' in l:
                punc_issues.append((line_no, "SEMICOLON", l[:80]))
            if '[' in l or ']' in l:
                punc_issues.append((line_no, "SQUARE_BRACKET", l[:80]))
            if '—' in l:
                punc_issues.append((line_no, "EM_DASH", l[:80]))
                
        prose = '\n\n'.join(prose_lines)
        res = surrogate.analyze(prose)
        
        risk = res.estimated_turnitin_risk * 100
        cv = res.burstiness_cv
        openers = res.participial_opener_count
        banned = res.banned_words_found
        prog = res.progressive_aspect_ratio
        
        status = "PASS" if (risk <= 15.0 and cv >= 0.380 and openers == 0 and len(banned) == 0 and len(punc_issues) == 0) else "FAIL"
        if status == "FAIL":
            all_passed = False
            
        print(f"[{status}] {name}: Risk={risk:.1f}% | CV={cv:.3f} | Openers={openers} | Banned={len(banned)} | Aspect={prog:.1%} | PuncIssues={len(punc_issues)}")
        if banned:
            print(f"       Banned words: {banned}")
        if openers > 0:
            print(f"       Opener count: {openers}")
        if punc_issues:
            print(f"       Punctuation issues ({len(punc_issues)}):")
            for p in punc_issues[:5]:
                print(f"         Line {p[0]} [{p[1]}]: {p[2]}")
                
    print(f"\nOVERALL AUDIT RESULT: {'ALL PASSED' if all_passed else 'ISSUES FOUND'}")

if __name__ == '__main__':
    audit()
