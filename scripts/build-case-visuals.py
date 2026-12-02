"""Original public engineering illustrations; no company screenshots or data."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'docs/assets'
def save(name, title, body):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="560" viewBox="0 0 900 560" role="img" aria-labelledby="title"><title id="title">{title}</title>
<defs><linearGradient id="paper" x2="1" y2="1"><stop stop-color="#f7fbff"/><stop offset="1" stop-color="#e5f0f9"/></linearGradient><linearGradient id="chip" x2="1" y2="1"><stop stop-color="#366c95"/><stop offset="1" stop-color="#18344e"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#cfdfec" stroke-width=".8"/></pattern></defs>
<rect width="900" height="560" fill="url(#paper)"/><rect width="900" height="560" fill="url(#grid)" opacity=".55"/>
<g font-family="Arial,sans-serif">{body}</g></svg>'''
    (ROOT / name).write_text(svg, encoding='utf-8')

pins = ''.join(f'<path d="M{310+i*35} 205v-42m0 232v42"/>' for i in range(8))
pins += ''.join(f'<path d="M280 {230+i*30}h-44m350 0h44"/>' for i in range(5))
save('case-fpga.svg', 'FPGA risk-control and validation illustration', f'''
<ellipse cx="450" cy="413" rx="240" ry="48" fill="#c9dcea" opacity=".5"/>
<g fill="none" stroke="#9cbdd3" stroke-width="3"><path d="M70 290H215V155H360M715 274h115M660 340h60v115h110M196 358H70M484 155V94h250"/>
<circle cx="70" cy="290" r="7" fill="#fff"/><circle cx="830" cy="274" r="7" fill="#fff"/><circle cx="830" cy="455" r="7" fill="#fff"/><circle cx="70" cy="358" r="7" fill="#fff"/><circle cx="734" cy="94" r="7" fill="#fff"/>
{pins}</g>
<rect x="275" y="200" width="350" height="210" rx="22" fill="#c8dce9"/><rect x="280" y="187" width="340" height="210" rx="20" fill="url(#chip)"/><rect x="303" y="209" width="294" height="165" rx="10" fill="none" stroke="#9ec9e0" opacity=".7"/>
<text x="450" y="280" text-anchor="middle" fill="#fff" font-size="39" font-weight="700">FPGA</text><text x="450" y="316" text-anchor="middle" fill="#c7e2f2" font-size="17">Rules · Logic · Validation</text>
<g fill="#fff" stroke="#bfd4e3"><rect x="65" y="91" width="172" height="75" rx="12"/><rect x="668" y="175" width="172" height="75" rx="12"/><rect x="645" y="362" width="195" height="75" rx="12"/></g>
<g fill="#254863" font-size="18" font-weight="600"><text x="87" y="124">Risk rules</text><text x="690" y="207">Reference model</text><text x="667" y="393">Hardware checks</text></g>
<g fill="#6b879b" font-size="14"><text x="87" y="147">A shared specification</text><text x="690" y="230">Compare each decision</text><text x="667" y="416">Measure on real devices</text></g>
<circle cx="775" cy="92" r="22" fill="#d9ebdf"/><path d="m765 92 7 7 12-15" fill="none" stroke="#39735c" stroke-width="4" stroke-linecap="round"/>
<text x="65" y="500" fill="#486c85" font-size="16">From a rule to a decision you can verify.</text>''')

events = ''.join(f'<rect x="{115+i*45}" y="{235-([1,2,4,3,6,4,5,7,4,2,5,3,4,6][i])*14}" width="17" height="{([1,2,4,3,6,4,5,7,4,2,5,3,4,6][i])*14}" rx="4" fill="{["#8db8d4","#4c8ab4","#196b9e"][i%3]}"/>' for i in range(14))
save('case-replay.svg', 'Virtual exchange scenario and log replay illustration', f'''
<rect x="58" y="66" width="784" height="428" rx="18" fill="#fff" stroke="#c5d9e8"/><path d="M58 117H842" stroke="#d6e4ee"/>
<g fill="#a7c0d2"><circle cx="86" cy="92" r="5"/><circle cx="104" cy="92" r="5"/><circle cx="122" cy="92" r="5"/></g><text x="153" y="98" fill="#476b84" font-size="17">Scenario replay</text>
{events}<path d="M103 245H782" stroke="#cfdfeb" stroke-width="2"/><circle cx="466" cy="245" r="8" fill="#b17428"/><path d="M466 131V339" stroke="#b17428" stroke-dasharray="5 6" stroke-width="2"/>
<rect x="488" y="270" width="267" height="54" rx="10" fill="#fff5e6"/><text x="507" y="303" fill="#82551c" font-size="16">An incident becomes a test case.</text>
<g fill="#eef5fa"><rect x="102" y="369" width="188" height="75" rx="10"/><rect x="357" y="369" width="188" height="75" rx="10"/><rect x="612" y="369" width="188" height="75" rx="10"/></g>
<g stroke="#8ab0ca" fill="none" stroke-width="2"><path d="M300 405h42m-9-7 9 7-9 7M555 405h42m-9-7 9 7-9 7"/></g>
<g fill="#2a5270" font-size="17" text-anchor="middle"><text x="196" y="413">Recorded events</text><text x="451" y="413">Replay &amp; stress</text><text x="706" y="413">Compare results</text></g>''')

save('case-monitor.svg', 'Configurable log checks and alert routing illustration', '''
<g fill="none" stroke="#9bbdd3" stroke-width="3"><path d="M222 172H330v115h110M222 362H330v-75h110M584 287H692V174h80M692 287v113h80"/><circle cx="330" cy="287" r="6" fill="#fff"/></g>
<g fill="#fff" stroke="#c1d7e7"><rect x="68" y="114" width="192" height="112" rx="13"/><rect x="68" y="304" width="192" height="112" rx="13"/><rect x="730" y="120" width="120" height="104" rx="13"/><rect x="730" y="346" width="120" height="104" rx="13"/></g>
<g fill="#b7cfe0"><rect x="92" y="140" width="20" height="9" rx="3"/><rect x="92" y="159" width="133" height="6" rx="3"/><rect x="92" y="175" width="115" height="6" rx="3"/><rect x="92" y="191" width="91" height="6" rx="3"/><rect x="92" y="330" width="20" height="9" rx="3"/><rect x="92" y="349" width="133" height="6" rx="3"/><rect x="92" y="365" width="115" height="6" rx="3"/><rect x="92" y="381" width="91" height="6" rx="3"/></g>
<circle cx="498" cy="287" r="92" fill="#dcebf5"/><circle cx="498" cy="287" r="70" fill="#23688f"/><path d="m472 287 17 18 37-42" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<text x="498" y="423" text-anchor="middle" fill="#254863" font-size="22" font-weight="600">Configurable checks</text><text x="498" y="454" text-anchor="middle" fill="#68849a" font-size="16">Files · Keywords · INI rules</text>
<path d="M766 157h48v31h-29l-13 9v-9h-6Z" fill="#5a977b"/><path d="m769 388 43-17-12 41-12-14-11 6 3-14Z" fill="#5596bb"/>
<text x="790" y="254" text-anchor="middle" fill="#52748b" font-size="17">LINE</text><text x="790" y="480" text-anchor="middle" fill="#52748b" font-size="17">Telegram</text>
<text x="68" y="475" fill="#486c85" font-size="16">Make the important signal easier to notice.</text>''')
print('Generated three original engineering illustrations.')
