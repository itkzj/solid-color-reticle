# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks for #9: self-drawn ring widths follow interface scale, not mixing."""
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src/as3'))
import controls  # noqa: E402

ART = (ROOT / 'src/as3/SolidReticleArt.as').read_text(encoding='utf-8')
HUD = (ROOT / 'src/as3/WhiteBladeHUD.as').read_text(encoding='utf-8')


def as3(expr, **env):
    for key, value in env.items():
        expr = re.sub(r'\b%s\b' % key, str(value), expr)
    for _ in range(8):
        nxt = re.sub(r'\((\w+)\?([^:?()]+):([^:?()]+)\)',
                     lambda m: '(%s if %s else %s)' % (m.group(2), m.group(1), m.group(3)), expr)
        if nxt == expr:
            break
        expr = nxt
    return float(eval(expr, {'__builtins__': {}}))


def main():
    body = ART[ART.index('public static function ring('):ART.index('private static function tick')]
    ink = re.search(r'var ink:Number=(.+?);', body).group(1)
    strokes = re.findall(r'stroke\(g,(.+?),([^,]+),LineScaleMode\.(\w+)\);', body)
    assert all(mode == 'NONE' for _, _, mode in strokes), strokes

    # Width expression -> independent expectation for (bold, pass, s).
    expected = {
        'ink+(pass?0:2*scale)': lambda b, p, s: ((10 if b else 6) if p == 0 else (8 if b else 4)) * s,
        'ink': lambda b, p, s: (8 if b else 4) * s,
        'ink+2*scale': lambda b, p, s: (10 if b else 6) * s,
        '((bold?1.25:.75)+(pass?0:1.25))*scale':
            lambda b, p, s: ((1.25 if b else .75) + (1.25 if p == 0 else 0)) * s,
    }
    widths = [w.strip() for w, _, _ in strokes]
    assert sorted(widths) == sorted(list(expected) + ['ink']), widths
    for expr in expected:
        for bold in (False, True):
            for pass_ in (0, 1):
                for scale in (1.0, 0.8, 0.7, 0.5):
                    got = as3(expr, bold=bold, **{'pass': pass_}, scale=scale,
                              ink=as3(ink, bold=bold, scale=scale))
                    want = expected[expr](bold, pass_, scale)
                    assert abs(got - want) < 1e-9, (expr, bold, pass_, scale, got, want)

    line = re.search(r'footprint\.graphics\.lineStyle\((.+?)\);', HUD).group(1)
    assert line.startswith('pass?4:6,') and 'LineScaleMode.NORMAL' in line, line
    assert 'LineScaleMode.NONE' not in HUD, 'footprint must follow the scaled HUD'

    for name in ('radius_bar', 'radius_red', 'radius_stapper', 'radiusTtypered', 'radiusTtypestapper', 'continiusLine'):
        code = controls.render(name)
        solid = str(name == 'continiusLine').lower()
        assert 'SolidReticleArt.ring(ink.graphics,value,%s,bold,interfaceScale)' % solid in code
        assert 'drawn==key && drawnBold==bold && drawnScale==interfaceScale' in code
        assert 'public function setWhiteBladeScale(value:Number):void' in code
        assert 'interfaceScale=value;' in code and 'interfaceScale*=' not in code

    gun = controls.render('GunMarkerUI')
    assert 'radiusMC as DisplayObjectContainer' in gun and 'mixing.setWhiteBladeScale(value)' in gun
    for name in controls.LINKAGES:
        code = controls.render(name)
        assert not re.search(r'radiusMC\.scale[XY]?\s*=', code), name
    print('ring scale checks passed: 4 stroke formulas, 4 scales, 2 weights, footprint NORMAL, 6 ring adapters')


if __name__ == '__main__':
    main()
