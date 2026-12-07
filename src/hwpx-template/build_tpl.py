import copy,re,zipfile,os,shutil
from lxml import etree
HP='http://www.hancom.co.kr/hwpml/2011/paragraph';NS={'hp':HP}
q=lambda t:'{%s}%s'%(HP,t)
def load(d,f): return etree.parse(f'{d}/Contents/{f}')
def top(r): return r.xpath('./hp:p',namespaces=NS)
def tbl(p): return p.xpath('./hp:run/hp:tbl',namespaces=NS)[0]
def cell(tb,r,c):
    for tc in tb.xpath('./hp:tr/hp:tc',namespaces=NS):
        a=tc.find('hp:cellAddr',NS)
        if a.get('rowAddr')==str(r) and a.get('colAddr')==str(c): return tc
    raise KeyError((r,c))
def paras(tc): return tc.xpath('./hp:subList/hp:p',namespaces=NS)
def ptext(p): return ''.join(p.xpath('.//hp:t//text()',namespaces=NS))
def nolseg(p):
    for l in p.findall(q('linesegarray')): p.remove(l)
def set_para(p,text):
    runs=p.findall(q('run'));r0=runs[0]
    for r in runs:
        for t in r.findall(q('t')): r.remove(t)
    for r in runs[1:]:
        if len(r)==0: p.remove(r)
    t=etree.SubElement(r0,q('t'));t.text=text;nolseg(p)
def append_para(p,text):
    ts=p.xpath('.//hp:t',namespaces=NS)
    if not ts: t=etree.SubElement(p.findall(q('run'))[-1],q('t'));t.text=text
    else:
        t=ts[-1]
        if len(t): t[-1].tail=(t[-1].tail or '')+text
        else: t.text=(t.text or '')+text
    nolseg(p)
def sub_para(p,old,new):
    s=ptext(p);assert old in s,(old,s);set_para(p,s.replace(old,new,1))
def C(tb,r,c,mode,val,pi=0):
    p=paras(cell(tb,r,c))[pi]
    {'set':set_para,'app':append_para}[mode](p,val) if mode!='sub' else sub_para(p,*val)

# ---------- 신청서 + 동의서 ----------
A='ax';s0=load(A,'section0.xml');r=s0.getroot();P=top(r)
for p in P[2:]: r.remove(p)            # 작성예시 페이지 제거
F=tbl(P[0])
C(F,1,5,'sub',('[ ]','[V]'),0);C(F,1,5,'sub',('[V]','[ ]'),1)
C(F,5,1,'app','  {{a_company}}');C(F,5,1,'set','(전화번호: {{a_tel}} )',1)
C(F,6,1,'app','  {{a_ceo}}');C(F,6,15,'app','  {{a_birth}}');C(F,7,1,'app','  {{a_addr}}')
C(F,9,1,'app','  {{a_faddr}}');C(F,10,3,'set','    {{a_tenure}}')
C(F,11,1,'app','  {{a_company}}');C(F,11,12,'app','  {{a_ceo}}')
C(F,12,3,'app','  {{a_codes}}');C(F,12,9,'app','  {{a_hitech}}');C(F,12,18,'app','  {{a_product}}')
for c,k in [(3,'a_site'),(8,'a_bldg'),(13,'a_mfg'),(19,'a_sub')]: C(F,14,c,'set','{{%s}}'%k)
C(F,25,10,'set',' {{a_company}}   (서명 또는 인)');C(F,26,7,'set',' {{a_authority}}  귀하')
s0.write(f'{A}/Contents/section0.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
s1=load(A,'section1.xml');P1=top(s1.getroot())
append_para(P1[16],'{{a_company}}');set_para(P1[17],'성    명 :  {{c_name}}          (인 또는 서명)')
s1.write(f'{A}/Contents/section1.xml',xml_declaration=True,encoding='UTF-8',standalone=True)

# ---------- 사업계획서 ----------
B='px';s=load(B,'section0.xml');r=s.getroot();P=top(r)
pic=copy.deepcopy(r.xpath('.//hp:pic',namespaces=NS)[0])
for p in P[5:]: r.remove(p)
cov=P[0].xpath('.//hp:tbl//hp:tbl',namespaces=NS)[0]
C(cov,0,1,'set','{{p_company}}');C(cov,1,1,'set','{{p_ceo}}     (서명 또는 인)')
T=tbl(P[1])
for (rr,cc,k) in [(3,2,'p_company'),(4,2,'p_caddr'),(5,2,'p_tel'),(5,6,'p_fax'),(6,2,'p_home'),(6,6,'p_crn'),(7,2,'p_ceo'),(7,6,'p_email'),(8,2,'p_ceohome'),(8,6,'p_birth'),(9,2,'p_mobile'),
                  (11,1,'p_codes'),(12,1,'p_product'),(13,1,'p_raw'),(19,3,'p_brn'),(20,3,'p_startb'),(21,3,'p_endb'),(22,3,'p_start')]:
    C(T,rr,cc,'app','  {{%s}}'%k)
for (rr,k) in [(15,'p_faddr'),(17,'p_zoning'),(18,'p_jimok')]: C(T,rr,3,'set','{{%s}}'%k)
C(T,16,3,'set','{{p_tenure}}')
for rr,k in [(23,'p_emk'),(24,'p_efk'),(25,'p_emf'),(26,'p_eff')]: C(T,rr,7,'set','{{%s}}'%k)
C(T,27,6,'set','{{p_site}} ㎡');C(T,28,6,'set','제조시설: {{p_mfg}} ㎡',0);C(T,28,6,'set','부대시설: {{p_sub}} ㎡',1);C(T,29,6,'set','{{p_ratio}}')
for rr,k in [(30,'p_basis'),(31,'p_cov'),(32,'p_far')]: C(T,rr,6,'set','{{%s}} %%'%k)
for rr,k,u in [(34,'p_inv_total','백만원'),(35,'p_inv_own','백만원'),(36,'p_inv_debt','백만원'),(37,'p_inv_for','천불'),(38,'p_inv_rate','%')]: C(T,rr,6,'set','{{%s}} %s'%(k,u))
C(T,40,1,'set','자가({{p_own}})',0);C(T,40,1,'set','임차({{p_rent}})',1)
C(T,40,4,'set','신규 건립 입주({{p_new}})',0);C(T,40,4,'set','기존 건물 입주({{p_exist}})',1)
C(T,40,8,'set','대({{p_big}})',0);C(T,40,8,'set','중({{p_mid}})',1);C(T,40,8,'set','소({{p_small}})',2)
U=tbl(P[2])
for rr,pre in [(4,'m'),(5,'s'),(9,'t')]:
    for cc,k in [(2,'now'),(9,'sum')]: C(U,rr,cc,'set','{{p_%s_%s}}'%(pre,k))
for i,rr in enumerate([6,7,8]):
    if rr!=6: C(U,rr,0,'set','{{p_su%d_n}}'%i)
    C(U,rr,2,'set','{{p_su%d_a}}'%i);C(U,rr,9,'set','{{p_su%d_s}}'%i)
for i,rr in enumerate([15,18,21,24,27]): C(U,rr,1,'set','{{p_step%d}}'%i)
C(U,14,6,'set','{{p_pdesc}}')
V=tbl(P[3])
for i,rr in enumerate(range(4,10)):
    for cc,k in [(0,'n'),(4,'c'),(8,'q'),(11,'r')]: C(V,rr,cc,'set','{{p_pf%d_%s}}'%(i,k))
for i,rr in enumerate(range(14,18)):
    for cc,k in [(0,'n'),(1,'c'),(3,'q'),(6,'k'),(7,'v')]: C(V,rr,cc,'set','{{p_ef%d_%s}}'%(i,k))
C(V,14,9,'set','대  기 ({{p_air}})종',0);C(V,14,9,'set','수  질 ({{p_water}})종',1);C(V,14,9,'set','소음ㆍ진동({{p_noise}})',2)
for cc,k in [(0,'w_life'),(2,'w_ind'),(3,'p_grid'),(5,'p_self'),(8,'f_oil'),(10,'f_gas'),(12,'f_etc')]: C(V,23,cc,'set','{{p_%s}}'%k)
W=tbl(P[4]);pc=paras(cell(W,3,0))[0]
pic.set('id','777000777');pic.set('instid','777000778')
w,h=44217,33893
for tag,attrs in [('orgSz',dict(width=w,height=h)),('curSz',dict(width=w,height=h)),('imgClip',dict(left=0,right=w,top=0,bottom=h)),('imgDim',dict(dimwidth=w,dimheight=h)),('sz',None)]:
    e=pic.find(q(tag))
    if attrs:
        for a,v in attrs.items(): e.set(a,str(v))
pic.find(q('sz')).set('width',str(w));pic.find(q('sz')).set('height',str(h))
HC='http://www.hancom.co.kr/hwpml/2011/core'
ri=pic.find(q('renderingInfo'));sc=ri.find('{%s}scaMatrix'%HC);sc.set('e1','1');sc.set('e5','1')
ir=pic.find(q('imgRect'))
for n,(x,y) in zip(['pt0','pt1','pt2','pt3'],[(0,0),(w,0),(w,h),(0,h)]): e=ir.find('{%s}%s'%(HC,n));e.set('x',str(x));e.set('y',str(y))
pic.find(q('rotationInfo')).set('centerX',str(w//2));pic.find(q('rotationInfo')).set('centerY',str(h//2))
pic.find('{%s}img'%HC).set('binaryItemIDRef','layout')
run=pc.findall(q('run'))[0];run.append(pic);etree.SubElement(run,q('t')).text='';nolseg(pc)
s.write(f'{B}/Contents/section0.xml',xml_declaration=True,encoding='UTF-8',standalone=True)
hp=open(f'{B}/Contents/content.hpf',encoding='utf-8').read()
hp=hp.replace('<opf:item id="image1" href="BinData/image1.bmp" media-type="image/unknown" isEmbeded="1"/>','<opf:item id="layout" href="BinData/layout.png" media-type="image/png" isEmbeded="1"/>')
open(f'{B}/Contents/content.hpf','w',encoding='utf-8').write(hp)
os.remove(f'{B}/BinData/image1.bmp')
from PIL import Image;Image.new('RGB',(4,3),'white').save(f'{B}/BinData/layout.png')
def pack(d,out):
    with zipfile.ZipFile(out,'w') as z:
        z.write(f'{d}/mimetype','mimetype',compress_type=zipfile.ZIP_STORED)
        for root,_,fs in os.walk(d):
            for f in sorted(fs):
                fp=os.path.join(root,f);arc=os.path.relpath(fp,d)
                if arc!='mimetype': z.write(fp,arc,compress_type=zipfile.ZIP_DEFLATED)
pack(A,'tpl_app.hwpx');pack(B,'tpl_plan.hwpx');print('built')
