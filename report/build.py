"""Build an anonymous course report. Private fields stay in local/submit."""
from pathlib import Path
import csv
import json
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'local/submit'
OUT.mkdir(exist_ok=True, parents=True)
EXP = HERE.parent / 'experiments'
doc = Document(ROOT / 'local/course/项目报告模板.docx')
ps = doc.paragraphs
people, repos, sample = doc.tables
private = '--private' in sys.argv
person = json.loads((OUT/'private.json').read_bytes()) if private else {}
topic = 'Qwen3-1.7B 本机推理优化：权重量化与 CPU 向量化'
author = person.get('name','个人项目')
sid = person.get('id','公开版隐去')
up = 'https://github.com/ggml-org/llama.cpp'
pr = f'{up}/pull/36471'
fork = 'https://github.com/L1rics06/llama.cpp'
data = 'https://github.com/L1rics06/qwen-materials'
course = f'{fork}/tree/course/qwen-inference/course'
def linked_text(p, url):
    link = OxmlElement('w:hyperlink')
    link.set(qn('r:id'), p.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = p.runs[-1]
    r.font.color.rgb = RGBColor.from_string('19456B')
    r.underline = True
    link.append(r._r)
    p._p.append(link)
doc.core_properties.author = author if private else 'L1rics06'
doc.core_properties.last_modified_by = doc.core_properties.author
doc.core_properties.title = topic
doc.core_properties.comments = ''
def replace(p, value):
    if not p.runs:
        p.add_run()
    p.runs[0].text = value
    for run in p.runs[1:]:
        run.text = ''
def drop(el):
    el.getparent().remove(el)
def font(r, size=11, bold=False):
    r.font.size=Pt(size)
    r.bold=bold
    r.font.name='Times New Roman'
    r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'宋体')
def cell(c, text, size=10.5, bold=False, align=0):
    p=c.paragraphs[0]
    replace(p,text)
    font(p.runs[0],size,bold)
    p.runs[0].italic=False
    p.runs[0].font.color.rgb=RGBColor.from_string('111111')
    p.alignment=align
    f=p.paragraph_format
    f.space_after=Pt(3)
    f.space_before=Pt(3)
    f.line_spacing=Pt(15)
def widths(t, ws):
    t.autofit=False
    for j,w in enumerate(ws):
        t.columns[j].width=Cm(w)
        for r in t.rows:
            r.cells[j].width=Cm(w)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
def table(rows, ws, right=(), orig=None, size=10.5):
    t=orig if orig is not None else doc.add_table(rows=0,cols=len(ws))
    t.style=sample.style
    while len(t.columns)<len(ws):
        t.add_column(Cm(ws[len(t.columns)]))
    while len(t.rows)<len(rows):
        t.add_row()
    while len(t.rows)>len(rows):
        drop(t.rows[-1]._tr)
    widths(t,ws)
    for i,row in enumerate(rows):
        for j,s in enumerate(row):
            cell(t.cell(i,j),s,size,i==0,2 if j in right else 0)
    return t
def para(s, title=False, small=False):
    p=doc.add_paragraph()
    f=p.paragraph_format
    f.space_before=Pt(7 if title else 4)
    f.space_after=Pt(3)
    f.line_spacing=Pt(16 if small else (21 if title else 20))
    f.keep_with_next=title
    f.widow_control=True
    font(p.add_run(s),10 if small else (12 if title else 11.5),title)
    return p
def head(i,new=False):
    doc._element.body.insert(-1,ps[i]._p)
    f=ps[i].paragraph_format
    f.page_break_before=new
    f.space_before=Pt(0 if new else 13)
    f.space_after=Pt(6)
def sub(s,new=False):
    p=para(s,True)
    if new:
        p.paragraph_format.page_break_before=True
        p.paragraph_format.space_before=Pt(0)
def plot(fig,name):
    fig.savefig(OUT/name,dpi=230,bbox_inches='tight',pad_inches=0.06)
    plt.close(fig)
    p=doc.add_paragraph()
    p.paragraph_format.line_spacing=1
    p.paragraph_format.space_after=Pt(1)
    p.alignment=1
    p.add_run().add_picture(str(OUT/name),width=Cm(15.8))
def read(path):
    with (EXP/path).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
for p in ps[4:]:
    drop(p._p)
drop(sample._tbl)
replace(ps[1],topic)
ps[1].runs[0].font.size=Pt(13)
replace(ps[2],'队员信息')
replace(ps[3],'仓库信息')
for p in ps[:4]:
    p.paragraph_format.space_before=Pt(2)
    p.paragraph_format.space_after=Pt(5)
foot=doc.sections[0].footer.paragraphs[0]
foot.alignment=1
page=OxmlElement('w:fldSimple')
page.set(qn('w:instr'),'PAGE')
foot._p.append(page)
table([['角色','姓名','学号'],['组长（独立完成）',author,sid]],[5,4,7],orig=people)
table([['仓库','URL'],['上游原始仓库',up],['核心仓库',fork],['资料仓库',data],['向上游 PR',pr]],[4.6,11.4],orig=repos)
for row, url in enumerate((up, fork, data, pr), start=1):
    p = repos.cell(row, 1).paragraphs[0]
    linked_text(p, url)
head(4)
para('“设一个两分半的‘泡茶’倒计时。”在第 T10 题里，三个版本都选对了计时器。两个版本把时长填成 150 秒，另一个却填成了 120 秒。要是直接执行，茶就会少泡半分钟。')
para('这道题让我把本机推理分成两个问题。模型多久能给出答案？生成的参数能不能直接使用？实验只记录模型输出，不调用真实工具。')
sub('从部署到代码优化')
para('基础实验使用同一份 Qwen3-1.7B 权重。我先把模型压缩成不同大小，再分别用 CPU 和显卡运行。除了测速，我还用 60 道题检查回答质量。')
para('进阶实验固定模型和硬件，只改 CPU 的计算方式。原版程序已经能并行处理多个数。我尝试让相邻四行共用一次输入处理，减少重复计算。')
sub('主要发现')
para('在显卡上，文件最小的版本每秒能生成 163.58 个文本片段（词元），但它答错了开头的计时题。另一组实验保留 8 位权重，只改计算代码。固定一个 CPU 性能核后，生成速度提高了 9.47%。')
p = para('课程代码与复现步骤',small=True)
linked_text(p,course)
font(p.add_run('　　　'),10)
font(p.add_run('原始数据与实验日志'),10)
linked_text(p,data+'/tree/main/experiments')
font(p.add_run('　　　'),10)
font(p.add_run('优化代码差异'),10)
linked_text(p,pr+'/files')
head(6,True)
plt.rcParams.update({'font.family':'Microsoft YaHei','axes.unicode_minus':False,'font.size':10})
blue='#19456B'
teal='#087E78'
fig,ax=plt.subplots(figsize=(8,1.3))
ax.set(xlim=(0,8),ylim=(0,1.4))
ax.axis('off')
for i,(a,b) in enumerate([('输入文本','拆成词元'),('预填充','一起处理输入'),('逐步生成','每步选一个词元'),('输出检查','核对工具和参数')]):
    x=.94+i*2.04
    ax.text(x,.93,a,ha='center',weight='bold',color=blue,fontsize=12)
    ax.text(x,.59,b,ha='center',color='#333333',fontsize=9.5)
    if i<3:
        ax.annotate('',xy=(x+1.32,.98),xytext=(x+.7,.98),arrowprops={'arrowstyle':'->','color':teal})
ax.plot([2.26,2.26,5.73,5.73],[.47,.34,.34,.47],color=teal,lw=1)
ax.text(4,.035,'分别测量输入速度和生成速度',ha='center',color=teal,fontsize=10)
plot(fig,'pipeline.png')
sub('模型怎样生成一句话')
para('模型把文字拆成小片段，称为词元（token）。读提示词时，模型可以同时处理多个词元。这个阶段叫预填充。生成回答时，模型每次只选一个新词元。下一步要用到刚选出的词元，因此生成过程要按顺序推进。')
para('模型会缓存前文的部分计算结果。但每生成一个词元，许多层仍要重新读取权重。权重是训练得到的数值。减少这些数值占用的空间，就有机会缩短读取时间。')
sub('量化怎样节省空间')
para('以 8 位格式 Q8_0 为例。原本用 16 位浮点数（FP16）保存 32 个权重，需要 64 字节。量化后，这组权重用 32 个整数和一个共同的步长表示。整数各占 1 字节，步长占 2 字节，合计只需 34 字节。')
para('步长取这组数的最大绝对值除以 127。假设步长为 0.01，权重 0.123 除以步长后是 12.3。取整得到 12，再乘回步长就变成 0.12。两者相差 0.003，这就是一次舍入带来的误差。')
para('更紧凑的 Q4_K_M 混用多种精度。它保留了部分 6 位和 32 位数据，所以实际文件大小要以测量为准。')
sub('为什么一次算四行')
para('计算一行输出时，程序把这行权重与输入向量对应相乘，再把乘积相加。这叫点积。CPU 可以用一条指令同时处理多个数，这种方式称为 SIMD。llama.cpp 原本已经这样做了。')
para('相邻四行用的是同一个输入。新版只计算一次输入的绝对值，四行也共用同一个输入步长。每行仍单独累加。权重在内存中的排列保持不变。')
para('这里用到的 AVX-VNNI 点积指令要求一组数不带符号。以权重 3、输入 −5 为例，3 × (−5) 可以改写成 (−3) × 5。程序把负号转到权重一侧，让输入的绝对值可以重复使用。反汇编显示，每四条点积指令只需一条取绝对值指令。')
para('有符号字节只能表示 −128 到 127。遇到 −128，取反可能越界。新版会放弃这组临时结果，交回原函数重算。最后剩下不足四行时，也由原函数处理。')
head(8,True)
sub('硬件与软件')
table([['项目','配置'],
['处理器与内存','Intel Core i7-13650HX，14 核，20 个逻辑处理器，32 GB 内存'],
['显卡','RTX 4060 Laptop GPU，显存 8188 MiB，驱动 621.40'],
['系统与编译器','Windows 11，Visual Studio 2026，MSVC 19.50，Release x64'],
['设备对照','同一份 llama.cpp b13792 程序，CUDA 13.5。CPU 组使用主存，显卡组将全部 29 层放到显卡上。']],[3.5,12.5])
sub('输入与对照')
para('模型取自 ModelScope 的 Qwen/Qwen3-1.7B，采用 Apache-2.0 许可。先将权重转换成 FP16 文件，再从同一份文件分别生成 Q8_0 和 Q4_K_M。三个版本都有约 17.2 亿个参数。推理框架 llama.cpp 采用 MIT 许可。')
para('代码对照以 4a1463166 为原版，以 df220ea96 为优化版。两边使用同一套程序，只替换 CPU 动态库。两边均开启 GGML_NATIVE 和 GGML_AVX_VNNI，关闭 GGML_CUDA。')
sub('如何计时与评分')
para('测速工具 llama-bench 使用合成输入。输入测试一次处理 512 个词元，生成测试逐个生成 128 个词元。两种测试分别计时。速度单位为词元每秒（token/s），不含加载模型、分词和采样。')
table([['实验','控制条件','测量方式'],
['线程数 A3','每种格式测 1、2、4、6、8、14、20 线程','每组 5 次，比较平均生成速度'],
['设备 A4','CPU 与显卡使用同一程序，固定 14 个 CPU 线程','先预热，正序和反序各测 5 次'],
['回答质量 A5','显卡运行。工具调用、计算、逻辑各 20 题','温度为 0，种子为 42。每题最多生成 64 个词元，反序再测一次'],
['单线程 B5','Q8_0，固定在逻辑处理器 6，每次生成 64 个词元','预热后交替测试两个版本，每版 6 个样本'],
['多线程 B5','Q8_0，14 线程，不绑核，每次生成 32 个词元','每版 4 个样本，交换顺序后再测一轮']],[2.8,6.65,6.55])
para('所有增幅均用未舍入的平均速度计算。正确性验证另取 WikiText-2 raw v1 测试集开头两段，每段 1024 个词元。语料来自 ggml-org/ci 的 927b364 版本，原数据卡列出 CC BY-SA 3.0 和 GFDL。',small=True)
p=para('输入版本、校验值与许可记录',small=True)
linked_text(p,data+'/blob/main/sources/README.md')
head(10,True)
sub('4.1  模型变小后，生成速度提高了多少？')
doc._element.body.insert(-1,sample._tbl)
table([['格式','大小 GB','CPU 输入','显卡输入','CPU 生成','显卡生成','加速比'],
['FP16','3.447','145.99','9230.33','15.22','62.32','4.09×'],
['Q8_0','1.834','132.46','9541.45','25.84','107.22','4.15×'],
['Q4_K_M','1.107','308.62','8771.31','36.69','163.58','4.46×']],[2.4,2,2.35,2.35,2.35,2.35,2.2],range(1,7),sample,10)
para('表 1　文件大小来自 A2。速度为 A4 每组 10 次的平均值，单位为词元每秒。最后一列用显卡生成速度除以同格式的 CPU 生成速度。',small=True)
rows=read('2026-12-30-a4/summary.csv')
fig,axes=plt.subplots(1,2,figsize=(8,2.8),gridspec_kw={'wspace':0.42})
for ax,phase,title in zip(axes,['pp512','tg128'],['输入处理（词元/秒）','逐步生成（词元/秒）']):
    sel=[r for r in rows if r['phase']==phase]
    for off,dev,color in [(-.19,'cpu',blue),(.19,'gpu',teal)]:
        vals=[float(r[dev+'_mean']) for r in sel]
        bars=ax.bar([i+off for i in range(3)],vals,.35,color=color,label=dev.upper())
        ax.bar_label(bars,fmt='%.0f' if phase=='pp512' else '%.1f',fontsize=8,padding=2)
    ax.set_xticks(range(3),['FP16','Q8_0','Q4_K_M'],fontsize=9)
    ax.set_ylim(0,max(vals)*1.32)
    ax.set_title(title,loc='left',color=blue,fontsize=11)
    ax.spines[['top','right','left']].set_visible(False)
    ax.tick_params(length=0,labelsize=8)
    ax.grid(axis='y',alpha=.19)
    ax.set_axisbelow(True)
axes[0].legend(ncol=2,fontsize=8,loc='upper left',frameon=False)
plot(fig,'throughput.png')
para('图 1　输入和生成速度分开测量，两图纵轴刻度不同。',small=True)
sub('固定显卡，只换权重格式')
para('从 FP16 换到 Q4_K_M，文件缩小了 67.88%。生成速度提高到原来的 2.62 倍。输入速度的均值却略有下降。两组输入测速波动都较大，无法确认量化能加快预填充。')
sub('固定权重格式，只换计算设备')
para('使用 Q4_K_M 时，显卡的生成速度是 CPU 的 4.46 倍。两组生成速度的样本标准差分别为 3.99 和 3.87 词元每秒。这组对照衡量的是更换设备带来的收益。')
sub('为什么多加线程，速度没有翻倍？')
para('CPU 单独测试时，线程从 4 增至 8，Q4_K_M 每秒只多生成约 3.6 个词元。两组顺序读取速度都接近 48 GB/s。主测仍选中默认的 14 线程，调参收益为零。')
para('按 Roofline 模型，内存带宽也会限制速度。量化减少了读取量，新增线程却仍要共享带宽。实验未直接测量总线流量，这一解释还有待验证。')

sub('4.2  格式正确，工具就能用对吗？',True)
table([['权重','JSON 可解析','完整工具调用','计算','逻辑','严格总分'],
['FP16','17/20','13/20','4/20','11/20','28/60'],
['Q8_0','17/20','13/20','4/20','12/20','29/60'],
['Q4_K_M','19/20','12/20','3/20','11/20','26/60']],[2.5,3.3,3.3,2.1,2.1,2.7],range(1,6))
para('表 2　每种格式各答 60 题。总分只统计完整工具调用、计算和逻辑三项。反序复测得到相同输出，不重复计分。',small=True)
para('程序按 JSON 格式读取工具指令。Q4_K_M 有 19 条输出符合格式，其中 7 条却填错了参数。开头的泡茶题就是一例。三版都选对了工具，只有 Q4_K_M 把 150 秒写成了 120 秒。')
para('量化也可能让答案由错变对。第 L12 题要求把三盏灯的开关状态全部取反。正确答案是 C。FP16 给 C 的概率为 40.54%，低于错误选项 D 的 53.48%。换成 Q8_0 后，C 以 47.98% 略高于 D 的 46.20%，模型改选了 C。')
para('模型每一步都给候选词元打分。两个选项分数接近时，微小的计算差异就可能改变选择。60 道自编题只能说明这组任务的表现，无法据此给模型的通用能力排名。')
sub('4.3  保持权重不变，四行复用能提速多少？')
table([['测试条件','原版速度','优化版速度','相对变化'],
['单线程，固定性能核','10.32 ± 0.10','11.30 ± 0.26','+9.47%'],
['14 线程，首次测试','29.97 ± 1.82','31.19 ± 0.36','+4.10%'],
['14 线程，交换顺序复测','31.08 ± 0.25','30.80 ± 0.65','−0.92%']],[5.4,3.9,3.9,2.8],(1,2,3))
para('表 3　数值为平均速度 ± 样本标准差，单位为词元每秒。前两组依次运行原版、优化版、优化版、原版。复测时先运行优化版。',small=True)
para('最初，我用 AVX2 手写点积，每行耗时 256.33 纳秒。编译器自动向量化只需 256.45 纳秒。两者几乎一样。于是我转向减少四行之间重复的输入处理。')
para('先只测第一层查询矩阵的点积。两版均开启 AVX-VNNI，四行复用在两轮中分别提速 21.9% 和 20.5%。测完整模型时，单线程提速为 9.47%。按阿姆达尔定律，只有部分计算变快，整体收益就会受到其余耗时的限制。')
para('第一版在多线程共用的循环里加了判断。反序测试时，14 线程速度下降了 5.76%。最终版把判断移到循环外，只有单线程才执行新代码。两轮多线程测试一升一降，没有观察到稳定收益。')

sub('4.4  提速后，计算结果是否改变？',True)
table([['检查','基线或范围','结果'],
['WikiText-2 困惑度','原版 12.1440 ± 1.30709','优化版 12.1440 ± 1.30709'],
['压缩预测记录','1,022 个位置，词表 151,936','两份文件 SHA-256 相同'],
['函数边界','4,096 个点积，1,120 个极值','5,216 项通过'],
['单列矩阵乘法','包含剩余 0 至 3 行的情况','CPU、CUDA 各 14/14'],
['本机 CPU CI','主测试、算子、模型测试','19/19、30,503/30,503、5/5']],[4.1,6.1,5.8],size=10)
para('表 4　用同一份 Qwen3-1.7B Q8_0 权重对照两个版本。困惑度测试使用单线程，每次只处理一个词元，以满足新代码的单列条件。',small=True)
sub('用同一段文字检查预测')
para('困惑度反映模型预测真实后文的难度。模型给实际出现的词元分配的概率越高，困惑度通常越低。这次只改变计算代码，所以我们关心的是两版结果是否一致。')
para('每段前半部分提供上下文，后半部分有 511 个可评分的位置。两段共 1,022 个位置。两版困惑度相同，保存下来的压缩预测文件也一致。这个结论只适用于本次样本和保存精度。')
sub('用自动化测试检查程序')
para('持续集成（CI）会重新构建指定版本，再检查单个运算和整模型的行为。本机测试关闭了“将警告视为错误”的选项。脚本在最后一步找不到计时命令，整趟运行中断。修复计时和下载环境后，单独重跑的 5 项模型测试全部通过。')
head(13)
para('在这台笔记本上，显卡配合 Q4_K_M 生成最快。若要让模型真的调用工具，还应检查时长、数量等参数。泡茶题说明，只检查输出格式会漏掉实际错误。')
para('在单个 CPU 性能核上，四行复用让 Q8_0 的生成速度提高了 9.47%。这项改动只针对单线程、单列输入和连续存放的 Q8_0 权重，输出为 32 位浮点数。下一步应换一台支持 AVX-VNNI 的机器复测，并扩大测试语料。')
para('2027 年 1 月 1 日已向 llama.cpp 提交 PR #36471。首页附有代码差异和审查记录的链接。',small=True)
head(15)
para('本项目使用 AI 辅助编写 Python 脚本和 C 内核，也用于设计题目、调试 Windows 构建、整理数据和撰写报告。实验数据来自本机运行。核验时检查模型与程序的校验值，对照汇编指令并测试边界输入。测速时交换运行顺序，评分时逐题核对原始输出。')
doc.save((OUT/'report.docx') if private else (OUT/'public.docx'))
if private:
    (OUT/'xuexitong.txt').write_text(f"""【一、队员信息】
题目名称：{topic}
组长：{author}（{sid}）
组员：无（单人项目）

【二、仓库信息】
上游原始仓库：{up}
核心仓库：{fork}
课程代码与复现说明：{course}
优化分支：{fork}/tree/perf/q8-single-thread
资料仓库：{data}
向上游 PR：{pr}
""",encoding='utf-8-sig')
