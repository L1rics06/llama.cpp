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
topic = 'Qwen / Gemma（Qwen3 量化与 SIMD 推理优化）'
number = person.get('number') or '__'
author = person.get('name','个人项目')
sid = person.get('id','公开版隐去')
up = 'https://github.com/ggml-org/llama.cpp'
pr = f'{up}/pull/36471'
fork = 'https://github.com/L1rics06/llama.cpp'
data = 'https://github.com/L1rics06/qwen-materials'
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
replace(ps[1],f'题目编号与名称：#{number}  {topic}' if private else topic)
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
    link = OxmlElement('w:hyperlink')
    link.set(qn('r:id'), p.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = p.runs[0]
    r.font.color.rgb = RGBColor.from_string('19456B')
    r.underline = True
    link.append(r._r)
    p._p.append(link)
head(4)
para('本地 Agent 收到一句“把明天十点的安排加入日历”后，需要读完指令，再逐个生成工具名和参数。用户既关心等待时间，也关心日期、时间是否正确。本项目用 Qwen3-1.7B 检验两个问题：降低权重精度能加快多少，保持权重不变时又能否靠 CPU 指令优化进一步提速？')
para('基础实验从同一份权重生成三种格式，分开测量输入处理、逐步生成和回答质量。进阶实验从 C 语言点积开始，比较编译器自动向量化、llama.cpp 原有 SIMD 和四行复用实现，最后将候选函数接入整模型。测试只模拟工具调用，不执行真实操作。')
sub('主要结果')
para('在同版程序中，Q4_K_M 在独显上的生成吞吐为 163.58 token/s，是同格式 CPU 的 4.46 倍。20 道工具调用题中，Q4_K_M 完整答对 12 道，Q8_0 答对 13 道。固定一个性能核后，Q8_0 候选函数使生成吞吐提高 9.47%。这三项结果来自不同对照，不能相乘。')
para('代码见核心仓库 course/qwen-inference 分支下的 course 目录。候选分支为 perf/q8-single-thread，逐次记录与图表见资料仓库 experiments 目录。',small=True)

head(6,True)
plt.rcParams.update({'font.family':'Microsoft YaHei','axes.unicode_minus':False,'font.size':10})
blue='#19456B'
teal='#087E78'
fig,ax=plt.subplots(figsize=(8,1.3))
ax.set(xlim=(0,8),ylim=(0,1.4))
ax.axis('off')
for i,(a,b) in enumerate([('输入文本','分词为 ID'),('预填充','计算并存储 KV'),('逐步生成','每步选一个词元'),('输出检查','解析 JSON 与评分')]):
    x=.94+i*2.04
    ax.text(x,.93,a,ha='center',weight='bold',color=blue,fontsize=12)
    ax.text(x,.59,b,ha='center',color='#333333',fontsize=9.5)
    if i<3:
        ax.annotate('',xy=(x+1.32,.98),xytext=(x+.7,.98),arrowprops={'arrowstyle':'->','color':teal})
ax.plot([2.26,2.26,5.73,5.73],[.47,.34,.34,.47],color=teal,lw=1)
ax.text(4,.035,'吞吐测量范围  pp512 与 tg128 分别独立运行',ha='center',color=teal,fontsize=10)
plot(fig,'pipeline.png')
para('预填充可以把多个输入位置放在一起计算，重复使用同一批权重。逐步生成时，下一个词元依赖上一步选择，单请求每步只有一个新输入向量。KV 缓存保留前文的键和值，线性层仍要读取权重并完成点积。')
sub('权重怎样变小')
para('Q8_0 把 32 个数分成一块。以最大绝对值除以 127 得到步长 d，将各值除以 d 再取整，零块直接写零。每块用 32 个有符号字节和一个半精度步长，共 34 字节，原 FP16 需要 64 字节。Q4_K_M 对不同张量混用 Q4_K、Q6_K 和 F32，不能直接按每个参数四位估算文件大小。')
sub('一次加载输入，计算四行输出')
para('设某块的权重为 w、输入为 x。将两组整数逐项相乘求和，再乘两侧步长，就得到该块的点积近似值。上游已有向量指令。改动把相邻四行放进一个循环，让四组累加器共用输入块的绝对值和步长，保留原有权重布局。')
para('AVX-VNNI 的 VPDPBUSD 接收一组无符号字节和一组有符号字节。利用 w × x = [w × sign(x)] × |x|，输入的绝对值只需求一次。例如 w = 3，x = −5 时，改写成 −3 × 5。汇编中能看到一次 VPABSB 和四次 VPDPBUSD。')
para('有符号字节的最小值 −128 取反得到 128，超出表示范围。若任一侧出现 −128，函数放弃这一组且不写回，从该组起使用原函数。尾部不足四行也交回原实现。仅单线程、单列、连续 Q8_0 权重和 F32 输出等条件满足时才进入这条路径。')

head(8,True)
para('测试机为 Windows 11，Intel Core i7-13650HX（14 核、20 个逻辑处理器）、32 GB 内存、RTX 4060 Laptop GPU（8188 MiB）。CPU 构建使用 Visual Studio 2026、MSVC 19.50、Release x64。GPU 驱动版本 621.40。')
sub('输入与版本')
para('从 ModelScope 的 Qwen/Qwen3-1.7B（Apache-2.0）转换出同一份 FP16 GGUF，再分别量化。三份文件均含 310 个张量、约 17.2 亿个参数。llama.cpp 采用 MIT 许可。权重修订号、SHA-256 与转换命令见核心仓库 course/a2-source.json 和 A2.md。')
para('CPU 扫描使用本机 Release 构建。跨设备对照统一使用 b13792 Windows CUDA 13.5 发行包，CPU 卸载 0 层，CUDA 卸载 29/29 层。候选补丁仅与上游 4a1463166 比较，双方均启用 GGML_NATIVE、GGML_AVX_VNNI，关闭 GGML_CUDA，只替换 CPU 动态库。')
sub('测量方法与控制变量')
table([['实验','固定条件与输入','重复与统计口径'],
['线程扫描 A3','三种格式，1 至 20 线程的七个取值','每组 5 次，比较平均吞吐'],
['后端 A4','14 线程，pp512 和 tg128 独立测试','预热后正反序各 5 次，报告均值与样本标准差'],
['质量 A5','自编中文工具、计算、逻辑各 20 题，温度 0，种子 42','每题最多 64 个词元，反序复测仅验证一致性'],
['内核 B5','单线程绑定逻辑处理器 6，Q8_0，tg64','预热后按原、改、改、原运行，每版 6 个计时样本'],
['回归 B5','14 线程不绑核，Q8_0，tg32','每版 4 个样本，再反序复测一轮']],[2.7,6.6,6.7])
para('llama-bench 使用合成输入。pp512 测处理 512 个输入词元的速率，tg128 测逐步生成 128 个词元的速率，均以 token/s 表示，不计模型加载、分词和采样。加速比取两组平均吞吐之比，增幅按未舍入值计算。')
para('另用 WikiText-2 raw v1 测试集开头两个 1024 词元块，每块后半段有 511 个预测位置。困惑度 PPL 等于真实下一词元平均负对数概率的指数，越低表示模型给真实后续的概率越高。语料来自 ggml-org/ci 的 927b364，原数据卡列出 CC BY-SA 3.0 和 GFDL。',small=True)

head(10,True)
sub('4.1  权重压缩、线程与后端')
doc._element.body.insert(-1,sample._tbl)
table([['格式','文件 GB','CPU 输入','GPU 输入','CPU 生成','GPU 生成','生成比'],
['FP16','3.447','145.99','9230.33','15.22','62.32','4.09×'],
['Q8_0','1.834','132.46','9541.45','25.84','107.22','4.15×'],
['Q4_K_M','1.107','308.62','8771.31','36.69','163.58','4.46×']],[2.4,2,2.35,2.35,2.35,2.35,2.2],range(1,7),sample,10)
para('表 1　文件大小取自 A2，速率为 A4 每组 10 次均值，生成比为同格式 GPU / CPU。Q4_K_M 的 CPU 和 GPU 生成标准差分别为 3.87 和 3.99 token/s。',small=True)
rows=read('2026-12-30-a4/summary.csv')
fig,axes=plt.subplots(1,2,figsize=(8,2.8),gridspec_kw={'wspace':0.42})
for ax,phase,title in zip(axes,['pp512','tg128'],['输入处理  pp512','逐步生成  tg128']):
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
para('图 1　同一批模型的两阶段吞吐。两图纵轴均为 token/s，刻度范围不同。',small=True)
para('Q4_K_M 比 FP16 小 67.88%。CUDA 逐步生成从 62.32 提高到 163.58 token/s，但输入吞吐从 9230 降到 8771，且两组输入测量的标准差均超过 1000。现有数据不能说明降位宽会提高预填充吞吐。')
para('Roofline 模型把性能上界写成计算峰值与“内存带宽 × 运算强度”两者的较小值。逐步生成时每个权重在单步中复用较少，压缩权重能减少访存；预填充可跨位置复用权重，解码量化块的额外指令也会影响速度。')
para('在独立的 A3 扫描中，Q4_K_M 从 4 线程加到 8 线程，生成从 32.02 提至 35.66 token/s，顺序读取带宽约为 48 GB/s。按每步读取全部张量一次估算，14 线程约需 1.101 × 40.95 = 45.10 GB/s。它只反映量级，未直接测量缓存未命中或内存总线流量。主测保留默认 14 线程，调参收益为零。')

sub('4.2  从能解析到能用对工具',True)
table([['权重','JSON 可解析','完整工具调用','计算','逻辑','严格总分'],
['FP16','17/20','13/20','4/20','11/20','28/60'],
['Q8_0','17/20','13/20','4/20','12/20','29/60'],
['Q4_K_M','19/20','12/20','3/20','11/20','26/60']],[2.5,3.3,3.3,2.1,2.1,2.7],range(1,6))
para('表 2　完整调用要求工具名和全部参数均正确。每种格式反序再跑 60 题，输出与本格式首轮逐词元相同。',small=True)
para('Q4_K_M 的 JSON 解析成功数最高，但其中 7 道未完整答对。只看格式会高估工具的可用性。样本只有 60 题，分差不足以支持对通用推理能力的排名。')
para('以第 L12 题为例，红绿蓝三盏灯中只有绿灯亮，全部取反后应选 C（红和蓝）。FP16 给 C 和 D 的概率分别为 40.54% 和 53.48%，选错了 D。Q8_0 分别为 47.98% 和 46.20%，改选 C。量化误差能改变分数相近的选项排序，影响方向随题目而变。')
sub('4.3  从点积到整模型')
table([['场景与顺序','上游均值 ± s','候选均值 ± s','相对变化'],
['单线程 tg64，ABBA','10.32 ± 0.10','11.30 ± 0.26','+9.47%'],
['14 线程 tg32，ABBA','29.97 ± 1.82','31.19 ± 0.36','+4.10%'],
['14 线程 tg32，BAAB','31.08 ± 0.25','30.80 ± 0.65','−0.92%']],[5.4,3.9,3.9,2.8],(1,2,3))
para('表 3　A 为上游，B 为候选 df220ea96。单位为 token/s，s 表示样本标准差。',small=True)
para('最初直接手写 AVX2 的耗时为 256.33 ns/行，编译器自动向量化为 256.45 ns/行，几乎相同。改成四行共享输入后，B3 在首层查询矩阵上比上游同指令集 AVX-VNNI 点积快 21.9% 和 20.5%。整模型还要执行注意力、归一化等操作，按 Amdahl 定律，局部收益会被其余耗时稀释。')
para('第一版在共享循环中增加判断，14 线程同长度反序测得 −5.76%。第二版将入口移到通用分块之前。14 线程绕过新内核，两轮增幅方向相反，故仅作为回归检查。B4 的 12.50% 使用了不同指令集基线，不计入 B5 的补丁收益。')

sub('4.4  数值正确性与持续集成',True)
table([['检查','基线或范围','结果'],
['WikiText-2 困惑度','上游 12.1440 ± 1.30709','候选 12.1440 ± 1.30709'],
['压缩预测记录','1,022 个位置，词表 151,936','两份文件 SHA-256 相同'],
['函数边界','4,096 个点积，1,120 个极值','5,216 项通过'],
['后端单列子集','Q8_0 × F32，含四行尾部','CPU、CUDA 各 14/14'],
['本机 CPU CI','主测试、算子、模型测试','19/19、30,503/30,503、5/5']],[4.1,6.1,5.8],size=10)
para('表 4　PPL 使用相同的 Qwen3-1.7B Q8_0 权重，CPU 单线程、微批次 1。两个进程并行运行，只比较结果。相同的压缩记录不能证明所有原始浮点值逐位相同，也不代表完整测试集。',small=True)
para('CI 从指定提交重新构建，分层检验编译、算子和模型行为。Windows 上关闭了警告即错误。上游脚本最后一步因缺少外部 time 命令退出，恢复下载代理并用 Bash 计时函数后单独复跑模型阶段通过。另测 Qwen3-0.6B 的 12 种格式，Q2_K 困惑度为 67.3273，上游脚本对它豁免阈值检查。其余 11 种均低于 20。这里记录的是本机检查。')
head(13)
para('若主要目标是单请求生成吞吐，本机优先选择 CUDA 与 Q4_K_M；涉及真实工具时，还要校验参数。若只能使用单个性能核，保持 Q8_0 原布局并共享输入，可在本机提高 9.47% 的生成吞吐。多线程尚未显示稳定收益。')
para('下一步应在其他支持 AVX-VNNI 的处理器上复测，扩大语料和工具题规模，并用硬件计数器验证带宽解释。已于 2027 年 1 月 1 日提交上游 PR #36471，提交时尚未合并。')
head(15)
para('项目使用 Codex 辅助讨论选题、编写 Python 脚本和 C 内核、自编测试题、调试 Windows 构建、整理数据和撰写报告。通过模型与程序哈希、反汇编、边界测试、反序复测和逐题输出交叉核验。实验数值来自本机运行。AI 自编题可能存在题型偏差，不能替代外部评测。')
para('复核入口：资料仓库 sources/README.md 汇集来源与许可，experiments/2026-12-31-b5 下的 summary.csv、wiki 和 ci 分别保存计时、预测校验和测试记录。',small=True)
doc.save((OUT/'report.docx') if private else (OUT/'public.docx'))
if private:
    (OUT/'xuexitong.txt').write_text(f"""【一、队员信息】
题目编号与名称：#{number} {topic}
组长：{author}（{sid}）
组员：无（单人项目）

【二、仓库信息】
上游原始仓库：{up}
核心仓库：{fork}
课程分支：{fork}/tree/course/qwen-inference
优化分支：{fork}/tree/perf/q8-single-thread
资料仓库：{data}
向上游 PR：{pr}
""",encoding='utf-8-sig')
