import json
import math
import os

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "questions.json")

# ==============================================================================
# Exact numerical verification helpers for comprehensive calculation problems
# ==============================================================================
def calc_stats_1d(vals):
    n = len(vals)
    mean = sum(vals) / n
    ua = math.sqrt(sum((v - mean) ** 2 for v in vals) / (n * (n - 1)))
    return mean, ua

def calc_ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    mxy = sum(x * y for x, y in zip(xs, ys)) / n
    mx2 = sum(x * x for x in xs) / n
    denom = mx * mx - mx2
    a = (mx * mxy - my * mx2) / denom
    b = (mx * my - mxy) / denom
    return mx, my, mxy, mx2, a, b

# Verify Exercise Class Problem 1 (Cube L, 50-div Vernier caliper, delta_inst=0.02, delta_est=0)
ex1_L = [142.32, 142.72, 142.90, 142.48, 142.84, 142.14, 142.06, 142.82, 142.26, 142.30]
ex1_mean, ex1_ua = calc_stats_1d(ex1_L)
ex1_V = ex1_mean ** 3
ex1_ub = 0.02 / math.sqrt(3)
ex1_sigL = math.sqrt(ex1_ua ** 2 + ex1_ub ** 2)
ex1_relV = 3 * ex1_sigL / ex1_mean
ex1_sigV = ex1_relV * ex1_V

# Verify Exercise Class Problem 2 (Metal R_t vs t, 10 points)
ex2_t = [0.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 40.0, 45.0]
ex2_R = [10.20, 10.35, 10.51, 10.64, 10.79, 10.94, 11.08, 11.22, 11.36, 11.53]
ex2_mt, ex2_mR, ex2_mtR, ex2_mt2, ex2_R0, ex2_k = calc_ols(ex2_t, ex2_R)

# Verify 23-24 Exam Problem 1 (Lead sphere density)
p23_d = [40.50, 40.52, 40.48, 40.52, 40.56, 40.52, 40.50, 40.48, 40.46, 40.52]
p23_mean_d, p23_ua_d = calc_stats_1d(p23_d)

# Verify 23-24 Exam Problem 2 (R_t vs t, 8 points)
p23_t = [5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 40.0]
p23_R = [10.35, 10.51, 10.64, 10.76, 10.94, 11.08, 11.22, 11.40]
p23_mt, p23_mR, p23_mtR, p23_mt2, p23_R0, p23_k = calc_ols(p23_t, p23_R)

# Verify 24-25 Exam Problem 2 (R_T vs T, 6 points)
p24_T = [310, 315, 320, 325, 330, 335]
p24_R = [11.20, 11.36, 11.49, 11.61, 11.79, 11.93]
p24_mT, p24_mR, p24_mTR, p24_mT2, p24_R0, p24_k = calc_ols(p24_T, p24_R)

# Verify 24-25 Exam Problem 3 (Cube L, 1mm plastic ruler)
p24_L = [112.3, 112.7, 114.0, 112.5, 113.4, 111.8, 112.1, 112.8, 111.0, 112.3]
p24_mean_L, p24_ua_L = calc_stats_1d(p24_L)

print(f"[Verify Ex1] mean={ex1_mean:.4f}, uA={ex1_ua:.5f}, uB={ex1_ub:.5f}, sigL={ex1_sigL:.5f}, V={ex1_V:.6e}, relV={ex1_relV*100:.4f}%, sigV={ex1_sigV:.4e}")
print(f"[Verify Ex2] mt={ex2_mt:.4f}, mR={ex2_mR:.5f}, mtR={ex2_mtR:.5f}, mt2={ex2_mt2:.4f}, R0={ex2_R0:.6f}, k={ex2_k:.6f}")
print(f"[Verify 23-24 OLS] mt={p23_mt:.4f}, mR={p23_mR:.5f}, mtR={p23_mtR:.4f}, mt2={p23_mt2:.4f}, R0={p23_R0:.5f}, k={p23_k:.6f}")
print(f"[Verify 24-25 OLS] mT={p24_mT:.4f}, mR={p24_mR:.5f}, mTR={p24_mTR:.4f}, mT2={p24_mT2:.4f}, R0={p24_R0:.6f}, k={p24_k:.6f}")
print(f"[Verify 24-25 Cube] mean={p24_mean_L:.4f}, uA={p24_ua_L:.5f}")

raw_questions = [
    # ==========================================================================
    # MODULE 1: 测量与误差 (18 题)
    # ==========================================================================
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、1",
        "text": "根据获得测量结果的不同方法，测量可分为（        ）测量和（        ）测量。",
        "options": [], "auto_key": [],
        "answer": "直接；间接\n解析：用仪器直接读出测量值的是直接测量；通过函数关系计算得到测量值的是间接测量。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、2",
        "text": "进行误差分析时，误差的来源主要有（        ）、（        ）、（        ）和（        ）等四个方面。",
        "options": [], "auto_key": [],
        "answer": "仪器；方法；环境；人员\n解析：高频必考填空（23-24 期末原题）。记忆口诀：人机料法环 → 人员、仪器、方法、环境。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、3",
        "text": "在实验中测得某物理量为 $593.2\\text{ nm}$，该量的理论值为 $589.3\\text{ nm}$，则测量的相对误差为（        ），修正值为（        ）。",
        "options": [], "auto_key": [],
        "answer": "$+0.66\\%$（或 $0.7\\%$）；$-3.9\\text{ nm}$\n解析：\n1. 绝对误差 $\\Delta x = x_{\\text{测}} - x_{\\text{真}} = 593.2 - 589.3 = +3.9\\text{ nm}$；\n2. 相对误差 $E = \\dfrac{+3.9}{589.3}\\times 100\\% = +0.66\\%$（误差一般取 1–2 位有效数字，可写 $0.66\\%$ 或 $0.7\\%$）；\n3. 修正值 $C = -\\Delta x = -3.9\\text{ nm}$（注意带负号和单位！）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、5",
        "text": "对某物理量进行多次等精度测量，用拉依达准则剔除坏值的依据是：误差大小超出（        ）范围的概率为 $0.3\\%$。",
        "options": [], "auto_key": [],
        "answer": "$\\pm 3\\sigma$（或 $(-3\\sigma, +3\\sigma)$）\n解析：拉依达准则即 $3\\sigma$ 准则，测量值落在 $(\\bar{x}-3\\sigma, \\bar{x}+3\\sigma)$ 内的概率为 $99.7\\%$，超出该范围的概率仅 $0.3\\%$，视为小概率事件（过失误差/坏值）应予剔除。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、7",
        "text": "对某物理量进行多次等精度测量，其精密度反映（        ）误差的大小，正确度反映（        ）误差的大小。",
        "options": [], "auto_key": [],
        "answer": "偶然（随机）；系统\n解析：精密度 = 数据离散程度 → 偶然误差；正确度 = 与真值符合程度 → 系统误差；准确度 = 精密度 + 正确度的综合反映。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、15",
        "text": "三角形三内角和的测量值是 $178{}^\\circ 38'$，其绝对误差等于（        ），修正值为（        ）。",
        "options": [], "auto_key": [],
        "answer": "$-1{}^\\circ 22'$；$+1{}^\\circ 22'$（或 $1{}^\\circ 22'$）\n解析：真值为 $180{}^\\circ 00'$。绝对误差 $\\Delta = 178{}^\\circ 38' - 180{}^\\circ 00' = -1{}^\\circ 22'$；修正值 $C = -\\Delta = +1{}^\\circ 22'$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、16",
        "text": "测量的四要素分别为（        ）、（        ）、（        ）和（        ）。",
        "options": [], "auto_key": [],
        "answer": "测量对象；测量单位；测量方法；测量准确度\n解析：23-24 期末原题填空 8！务必完整背熟。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、20",
        "text": "零差为 $2\\text{ mA}$ 的电流表，测量某电流读数是 $26\\text{ mA}$，则修正值是（        ）。",
        "options": [], "auto_key": [],
        "answer": "$-2\\text{ mA}$\n解析：零差即零点系统误差 $\\Delta_0 = +2\\text{ mA}$，修正值与误差等值异号，故 $C = -2\\text{ mA}$（修正后真值为 $26 - 2 = 24\\text{ mA}$）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、21",
        "text": "某温度的真值为 $23.45\\;{}^\\circ\\text{C}$，已知绝对误差为 $0.06\\;{}^\\circ\\text{C}$，则修正值是（        ），测量结果为（        ）。",
        "options": [], "auto_key": [],
        "answer": "$-0.06\\;{}^\\circ\\text{C}$；$23.51\\;{}^\\circ\\text{C}$\n解析：修正值 $C = -\\Delta x = -0.06\\;{}^\\circ\\text{C}$；由 $\\Delta x = x_{\\text{测}} - x_{\\text{真}}$ 得 $x_{\\text{测}} = 23.45 + 0.06 = 23.51\\;{}^\\circ\\text{C}$（别漏单位！）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "习题课母题", "number": "一、24",
        "text": "偶然误差具有的三个特征为（        ）、（        ）和（        ）。",
        "options": [], "auto_key": [],
        "answer": "单峰性；有界性；对称性（答“抵偿性”也可）\n解析：24-25 期末原题填空 8 同样考查正态分布三大特性：单峰、有界、对称。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "选择题", "source": "习题课母题", "number": "二、10",
        "text": "误差可分为系统误差和偶然误差，下列哪种属于偶然误差？（ ）",
        "options": [
            {"label": "A", "text": "千分尺存在零差而产生的误差。"},
            {"label": "B", "text": "由于仪器量具没有调整到理想状态而引起的测量误差。"},
            {"label": "C", "text": "由于多次测量结果的随机性而产生的误差。"},
            {"label": "D", "text": "由于实验测量公式的近似而产生的误差。"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：A、B 属于仪器/装置系统误差，D 属于理论/方法系统误差，只有 C 源于随机性，属于偶然误差（23-24 期末单选 9 原题）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、2",
        "text": "进行误差来源分析时，误差来源主要有（        ）、（        ）、（        ）和（        ）等四个方面。",
        "options": [], "auto_key": [],
        "answer": "仪器；方法；环境；人员\n解析：23-24 期末真题原题，每空 2 分共 8 分！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、7",
        "text": "三角形三内角和的测量值是 $178{}^\\circ 58'$，修正值是（        ）。",
        "options": [], "auto_key": [],
        "answer": "$1{}^\\circ 2'$（或 $+1{}^\\circ 02'$）\n解析：修正值 $C = x_{\\text{真}} - x_{\\text{测}} = 180{}^\\circ 00' - 178{}^\\circ 58' = +1{}^\\circ 02'$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、8",
        "text": "测量四要素分别是（        ）、（        ）、（        ）和（        ）。",
        "options": [], "auto_key": [],
        "answer": "测量对象；测量单位；测量准确度；测量方法\n解析：23-24 期末真题，4 空共 8 分，必背！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、1",
        "text": "用螺旋测微计测量长度时，扣除零差是为了消除（ ）。",
        "options": [
            {"label": "A", "text": "系统误差"},
            {"label": "B", "text": "偶然误差"},
            {"label": "C", "text": "过失误差"},
            {"label": "D", "text": "估读误差"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：零差是恒定的仪器系统误差，扣除零差（加修正值）就是消除系统误差。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、9",
        "text": "误差可分为系统误差和偶然误差，下列哪种属于偶然误差？（ ）",
        "options": [
            {"label": "A", "text": "由于千分尺存在零差而产生的误差。"},
            {"label": "B", "text": "由于仪器量具没有调整到理想状态而引起的测量误差。"},
            {"label": "C", "text": "由于多次测量结果的随机性而产生的误差。"},
            {"label": "D", "text": "由于实验测量公式的近似而产生的误差。"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：多次测量结果的随机性产生偶然误差。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、1",
        "text": "测量按照方法分类，能用仪器直接读出测量值的是（        ），通过函数关系计算得到测量值的是（        ）。",
        "options": [], "auto_key": [],
        "answer": "直接测量；间接测量\n解析：24-25 期末真题第 1 题。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、2",
        "text": "关于误差的概念中，精密度指测量数据之间相互离散的程度，表示（        ）误差的大小；正确度是指测量结果与真值的符合程度，表示（        ）误差的大小；（        ）是精密度与正确度的综合反映。",
        "options": [], "auto_key": [],
        "answer": "偶然；系统；准确度（精确度）\n解析：24-25 期末真题，三度概念高频必考。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、8",
        "text": "A 类不确定度符合正态分布的统计规律，其具有的三个特性是：（        ）、（        ）、（        ）。",
        "options": [], "auto_key": [],
        "answer": "单峰；有界；对称\n解析：正态分布三大核心特征：单峰性、有界性、对称性。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },
    {
        "module": "测量与误差", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、8",
        "text": "用三个温度计分别对同一温度进行多次测量，测量值以 $99.7\\%$ 的概率（在有限次测量中近似为 $100\\%$ 的概率）落在以下范围内，请用对比法进行分析，以下哪一组数据中，至少有两个温度计存在系统误差？（ ）",
        "options": [
            {"label": "A", "text": "$T=(36.5\\pm 0.8)\\;{}^\\circ\\text{C},\\; T=(36.2\\pm 0.4)\\;{}^\\circ\\text{C},\\; T=(37.3\\pm 0.6)\\;{}^\\circ\\text{C}$"},
            {"label": "B", "text": "$T=(36.9\\pm 0.6)\\;{}^\\circ\\text{C},\\; T=(36.1\\pm 0.7)\\;{}^\\circ\\text{C},\\; T=(37.2\\pm 0.3)\\;{}^\\circ\\text{C}$"},
            {"label": "C", "text": "$T=(34.6\\pm 0.5)\\;{}^\\circ\\text{C},\\; T=(36.3\\pm 0.8)\\;{}^\\circ\\text{C},\\; T=(37.9\\pm 0.6)\\;{}^\\circ\\text{C}$"},
            {"label": "D", "text": "$T=(35.5\\pm 0.4)\\;{}^\\circ\\text{C},\\; T=(36.4\\pm 0.6)\\;{}^\\circ\\text{C},\\; T=(38.3\\pm 0.4)\\;{}^\\circ\\text{C}$"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：判断各区间有无公共交集！\n- A 三个区间：$[35.7,37.3]$、$[35.8,36.6]$、$[36.7,37.9]$（前两个有交集 $[35.8,36.6]$，可能仅第 3 个有系统误差）；\n- B 三个区间：$[36.3,37.5]$、$[35.4,36.8]$、$[36.9,37.5]$（第 1 与第 2、第 1 与第 3 均有交集）；\n- **C 三个区间：$[34.1, 35.1]$、$[35.5, 37.1]$、$[37.3, 38.5]$——两两完全不相交！** 真值最多只能落在其中一个区间内，因此**至少有两个**温度计存在系统误差！\n- D 三个区间：$[35.1,35.9]$、$[35.8,37.0]$、$[37.9,38.7]$（前两个在 $[35.8,35.9]$ 相交，可能只有第 3 个有系统误差）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.1 测量与误差核心概念"
    },

    # ==========================================================================
    # MODULE 2: 有效数字与读数 (30 题)
    # ==========================================================================
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、4",
        "text": "遵循有效数字的运算法则，计算：$10.0\\times 0.020 + 48.13 =$（        ），$\\dfrac{10^2}{114.3 - 14.2987} =$（        ）。",
        "options": [], "auto_key": [],
        "answer": "$48.33$；$1.0$\n解析：\n1. $10.0\\times 0.020 = 0.20$（2 位有效数字，可疑位在百分位），再 $+48.13$（百分位对齐）$= 48.33$；\n2. 分母 $114.3 - 14.2987 = 100.0$（小数点后 1 位，4 位有效数字），分子 $10^2$ 若按 2 位有效数字（$1.0\\times 10^2$）则 $\\dfrac{10^2}{100.0} = 1.0$（若视 $10^2$ 为精确常数或 2 位，习题课常写 $1.0$ 或 $1.000$，注意考试看题干写法）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、6",
        "text": "用量程为 $1.5\\text{ mA}$，刻有 $75$ 小格的 $1.0$ 级毫安表测电流，指针指在 $25$ 小格上，则测量值为（        ），仪器误差为（        ）。",
        "options": [], "auto_key": [],
        "answer": "$0.50\\text{ mA}$；$0.015\\text{ mA}$（或 $0.02\\text{ mA}$）\n解析：\n1. 先算仪器误差：$\\Delta_{\\text{仪}} = \\text{量程}\\times\\text{级别}\\% = 1.5\\times 1.0\\% = 0.015\\text{ mA}$（误差在小数点后第 2 位！）；\n2. 再算读数：每格 $1.5/75 = 0.02\\text{ mA}$，$25$ 格 $= 25\\times 0.02 = 0.50\\text{ mA}$，读至误差所在位（小数点后 2 位），故为 $0.50\\text{ mA}$！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、9",
        "text": "电阻测量值的平均值为 $5.81447\\text{ k}\\Omega$，不确定度为 $0.06\\text{ k}\\Omega$，则测量结果应表示为（        ）。",
        "options": [], "auto_key": [],
        "answer": "$R = (5.81 \\pm 0.06)\\text{ k}\\Omega$\n解析：不确定度 $0.06\\text{ k}\\Omega$ 末位在小数点后第 2 位，平均值末位必须与其对齐，四舍五入得 $5.81$；别忘加括号和单位！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.3 测量结果表达式 5 大禁区"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、12",
        "text": "周长 $L=2\\pi R$ 中的 $2$ 是（        ）位有效数字，$0.050\\text{ cm}$ 是（        ）位有效数字，$(3.842\\pm 0.012)\\text{ kg}$ 中的 $3.842$ 是（        ）位有效数字。",
        "options": [], "auto_key": [],
        "answer": "无穷（多）；2；4\n解析：公式中的自然数系数 $2$ 视为无穷多位有效数字；$0.050$ 前面的 0 无效，末尾的 0 有效，共 2 位；$3.842$ 有 4 位有效数字。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、13",
        "text": "根据有效数字的含义，由若干（        ）数字加上一位可疑数字，便组成了有效数字。请根据有效数字的运算规则计算：$\\dfrac{4.0345}{9.0121 - 9.011} + \\lg 10.00 + 58.5 =$（        ），$666.30\\times 50\\div 0.100 =$（        ）。",
        "options": [], "auto_key": [],
        "answer": "可靠；$4\\times 10^3$；$3.3\\times 10^5$（或 $33\\times 10^4$）\n解析（23-24 期末原题！极易错）：\n1. $9.0121 - 9.011 = 0.001$（减法对齐小数点后 3 位，仅剩 **1 位**有效数字！）；\n2. $4.0345 / 0.001 = 4\\times 10^3$（1 位有效数字，可疑位在**千位**！）；\n3. $\\lg 10.00 = 2.0000$，再 $+ 58.5 + 4\\times 10^3$，加减法对齐最靠前的可疑位（千位）→ 仍为 **$4\\times 10^3$**！\n4. $666.30\\times 50\\div 0.100 = 333150$，因 $50$ 为 **2 位**有效数字，保留 2 位 → **$3.3\\times 10^5$**。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、14",
        "text": "下面是错误的结果表达式 $m = 75.380\\pm 0.5\\text{ kg}$，请改正：（        ）。",
        "options": [], "auto_key": [],
        "answer": "$m = (75.4 \\pm 0.5)\\text{ kg}$\n解析：两处错误：① 测量值小数位（3 位）未与不确定度（1 位）对齐，修约为 $75.4$；② 缺少括号，单位应放在括号外（23-24 期末填空 4 原题）。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.3 测量结果表达式 5 大禁区"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、17",
        "text": "在满足测量条件下，用米尺测量某一长度 $L$ 约为 $66.6\\text{ mm}$，若用游标最小分度为 $0.05\\text{ mm}$ 的游标卡尺来测量，有效数字应有（        ）位，若用最小分度为 $0.01\\text{ mm}$ 的螺旋测微计来测量，有效数字应有（        ）位。",
        "options": [], "auto_key": [],
        "answer": "4；5\n解析（23-24 期末填空 9 原题）：\n- $0.05\\text{ mm}$ 游标卡尺（不可估读）读到小数点后 2 位：$66.60\\text{ mm}$ → **4 位**；\n- $0.01\\text{ mm}$ 螺旋测微计（可估读到下一位即 $0.001\\text{ mm}$）读到小数点后 3 位：$66.600\\text{ mm}$ → **5 位**！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "习题课母题", "number": "一、25",
        "text": "遵循有效数字的运算法则，计算：$123.98 - 40.456 + 7.8 =$（        ），$\\sqrt{100.00}\\times 0.011 =$（        ）。",
        "options": [], "auto_key": [],
        "answer": "$91.3$；$0.11$\n解析：\n1. $123.98 - 40.456 + 7.8 = 91.324$，加减法对齐小数点后最少的 1 位（$7.8$）→ $91.3$；\n2. $\\sqrt{100.00} = 10.000$（5 位），乘以 $0.011$（2 位有效数字）→ 保留 2 位 $= 0.11$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、1",
        "text": "某物体的质量为 $60.966\\text{ g}$，若用测量范围为 $0\\sim 200\\text{ g}$、最小分度为 $0.02\\text{ g}$ 的数字电子秤来称量，其值为（ ）。",
        "options": [
            {"label": "A", "text": "$60.966\\text{ g}$"},
            {"label": "B", "text": "$60.97\\text{ g}$"},
            {"label": "C", "text": "$60.96\\text{ g}$"},
            {"label": "D", "text": "$60.9660\\text{ g}$"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析（23-24 期末单选 5 原题）：数显电子秤无估读误差，读数必须是分辨率 $0.02\\text{ g}$ 的整数倍（末位只能是偶数！），$60.97$ 不是 $0.02$ 的整数倍，故显示 $60.96\\text{ g}$！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、2",
        "text": "关于有效数字的说法，正确的是（ ）。",
        "options": [
            {"label": "A", "text": "有效数字的最后一位一定是误差所在位。"},
            {"label": "B", "text": "有效数字位数的多少只与仪器的准确度有关。"},
            {"label": "C", "text": "单位换算会影响有效数字位数。"},
            {"label": "D", "text": "“0”在数字末尾时不算作有效数字。"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：有效数字最后一位是可疑数字（即误差所在位），A 对；位数由被测量大小和仪器准确度共同决定，B 错；单位换算不改变有效数字位数，C 错；末尾的 0 是有效数字，D 错。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、3",
        "text": "下列测量结果中，测量准确度最低的是（ ）。",
        "options": [
            {"label": "A", "text": "$(154.98\\pm 0.02)\\text{ mm}$"},
            {"label": "B", "text": "$(5.498\\pm 0.002)\\text{ mm}$"},
            {"label": "C", "text": "$(1.5498\\pm 0.0002)\\text{ mm}$"},
            {"label": "D", "text": "$(2.214\\pm 0.001)\\text{ mm}$"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：比较**相对不确定度** $\\sigma/\\bar{N}$（或直接看有效数字位数）：A、B、C 有效数字分别是 5、4、5 位，算相对不确定度：A $=0.013\\%$，B $=0.036\\%$，C $=0.013\\%$，**D $=0.001/2.214 = 0.045\\%$** 最大，因此 D 的测量准确度最低！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、5",
        "text": "下述测长度量的读数中，可能是用 $50$ 分度游标卡尺读出的是（  ）；可能是用千分尺（螺旋测微计）读出的是（  ）。",
        "options": [
            {"label": "A", "text": "$3.02\\text{ mm}$"},
            {"label": "B", "text": "$2.25\\text{ mm}$"},
            {"label": "C", "text": "$3.657\\text{ mm}$"},
            {"label": "D", "text": "$2.75\\text{ mm}$"}
        ],
        "auto_key": ["A", "C"],
        "answer": "A（50 分度游标卡尺）；C（千分尺）\n解析：50 分度游标卡尺分度值 $0.02\\text{ mm}$，不估读，末位为小数点后 2 位且为偶数 → A ($3.02\\text{ mm}$)；千分尺分度值 $0.01\\text{ mm}$，估读至千分位 → C ($3.657\\text{ mm}$)。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、6",
        "text": "下列测量结果正确的表达式是（ ）。",
        "options": [
            {"label": "A", "text": "$R=(5.21\\pm 0.007)\\;\\Omega$"},
            {"label": "B", "text": "$\\lambda=(654\\pm 100)\\text{ nm}$"},
            {"label": "C", "text": "$L=(15.2\\pm 0.61)\\text{ cm}$"},
            {"label": "D", "text": "$Y=(1.89\\pm 0.03)\\times 10^{11}\\text{ Pa}$"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：A 未对齐（2 位 vs 3 位）；B 不确定度 100 末位在百位但 654 写到个位（应写 $(6.5\\pm 1.0)\\times 10^2\\text{ nm}$）；C 未对齐且不确定度首位为 6 应只留 1 位；**D 对齐、括号、统一指数、单位全正确！**",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.3 测量结果表达式 5 大禁区"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、8",
        "text": "$B=(17.32\\pm 0.02)\\text{ cm},\\; C=(2.684\\pm 0.001)\\text{ cm},\\; D=(100\\pm 2)\\text{ cm},\\; E=(20.004\\pm 0.005)\\text{ cm}$，则 $B+C+D-E =$（ ）。",
        "options": [
            {"label": "A", "text": "$100.0\\pm 0.2\\text{ cm}$"},
            {"label": "B", "text": "$100\\pm 2\\text{ cm}$"},
            {"label": "C", "text": "$100.00\\pm 0.02\\text{ cm}$"},
            {"label": "D", "text": "$100.000\\pm 0.003\\text{ cm}$"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析：最佳值 $= 17.32 + 2.684 + 100 - 20.004 = 100.000$；合成不确定度 $\\sigma = \\sqrt{0.02^2 + 0.001^2 + 2^2 + 0.005^2} \\approx 2\\text{ cm}$（误差由最大的 $2\\text{ cm}$ 主导），对齐个位得 $100\\pm 2\\text{ cm}$。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、9",
        "text": "测量约为 $1.5\\text{ V}$ 的电压时要求其结果的相对误差小于 $1.5\\%$，应选用下列哪种规格的伏特表？（ ）",
        "options": [
            {"label": "A", "text": "$0.5$ 级，量程为 $5\\text{ V}$"},
            {"label": "B", "text": "$1.0$ 级，量程为 $3\\text{ V}$"},
            {"label": "C", "text": "$2.5$ 级，量程为 $1.5\\text{ V}$"},
            {"label": "D", "text": "$0.5$ 级，量程为 $3\\text{ V}$"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：逐项算相对误差 $E = \\dfrac{\\text{量程}\\times\\text{级别}\\%}{1.5}$：\n- A：$5\\times 0.5\\% / 1.5 = 1.67\\% > 1.5\\%$；\n- B：$3\\times 1.0\\% / 1.5 = 2.0\\% > 1.5\\%$；\n- C：$1.5\\times 2.5\\% / 1.5 = 2.5\\% > 1.5\\%$；\n- **D：$3\\times 0.5\\% / 1.5 = 1.0\\% < 1.5\\%$**，满足要求！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、13",
        "text": "用一个准确度级别 $0.5$ 级、量程 $15\\text{ mA}$、最小刻度 $0.1\\text{ mA}$ 的指针式电流表，测量大小约为 $12\\text{ mA}$ 的电流，其仪器误差是（ ）。",
        "options": [
            {"label": "A", "text": "$0.06\\text{ mA}$"},
            {"label": "B", "text": "$0.075\\text{ mA}$"},
            {"label": "C", "text": "$0.020\\text{ mA}$"},
            {"label": "D", "text": "$0.010\\text{ mA}$"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析（23-24 期末单选 8 原题）：指针式电表仪器误差按**量程**算，不按读数算！$\\Delta_{\\text{仪}} = 15\\text{ mA} \\times 0.5\\% = 0.075\\text{ mA}$！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、14",
        "text": "关于估读误差的说法正确的是（ ）。",
        "options": [
            {"label": "A", "text": "估读误差是仪器误差的一部分。"},
            {"label": "B", "text": "任何情况下估读误差都是最小刻度的 $1/5$。"},
            {"label": "C", "text": "有些测量不存在估读误差。"},
            {"label": "D", "text": "估读误差可以修正。"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：游标卡尺、数字秒表、电子秤、电阻箱等不可估读/数显仪器不存在估读误差（$\\Delta_{\\text{估}}=0$），C 正确！估读误差与仪器误差共同构成 B 类不确定度，A 错。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、15",
        "text": "下列说法中正确的是（ ）。",
        "options": [
            {"label": "A", "text": "仪器误差是 A 类不确定度。"},
            {"label": "B", "text": "仪器误差等于 B 类不确定度。"},
            {"label": "C", "text": "估读误差是 A 类不确定度的分量之一。"},
            {"label": "D", "text": "数显仪器一般不存在估读误差。"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：仪器误差和估读误差都属于 B 类不确定度分量（需除以 $\\sqrt{3}$ 再方和根合成），故 A、B、C 全错；数显仪器一般无估读误差，D 对。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、16",
        "text": "计算不确定度时，角度应该使用哪种单位？（ ）",
        "options": [
            {"label": "A", "text": "弧度"},
            {"label": "B", "text": "度、分、秒"},
            {"label": "C", "text": "带小数的度"},
            {"label": "D", "text": "以上三种都对"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：三角函数求导 $\\mathrm{d}(\\sin\\theta) = \\cos\\theta\\,\\mathrm{d}\\theta$ 仅在 $\\theta$ 用**弧度（rad）**时成立！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、17",
        "text": "单摆测周期时，摆长是 $l = 1000\\text{ mm}$，重力加速度 $g$ 取（ ）最合适。",
        "options": [
            {"label": "A", "text": "$10\\text{ m/s}^2$"},
            {"label": "B", "text": "$9.8\\text{ m/s}^2$"},
            {"label": "C", "text": "$9.79\\text{ m/s}^2$"},
            {"label": "D", "text": "$9.792\\text{ m/s}^2$"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：摆长 $l=1000\\text{ mm}$ 有 **4 位**有效数字，常数 $g$ 至少取与参与运算有效数字相同或更多（4 位），故选 D ($9.792\\text{ m/s}^2$)。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "习题课母题", "number": "二、18",
        "text": "已知圆的半径 $R = 50.23\\text{ cm}$，间接测量圆的面积时，$\\pi$ 取（ ）最合适。",
        "options": [
            {"label": "A", "text": "$3.14$"},
            {"label": "B", "text": "$3.14156$"},
            {"label": "C", "text": "$3.1416$"},
            {"label": "D", "text": "$3.1$"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：$R=50.23\\text{ cm}$ 为 **4 位**有效数字，无理常数 $\\pi$ 应比参与运算的最少有效数字**多取 1 位**（即 5 位），且 $3.14159\\dots$ 修约 5 位是 **$3.1416$**！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、3",
        "text": "根据有效数字的含义，由若干（        ）数字加上一位可疑数字，便组成了有效数字。请根据有效数字的运算规则计算 $\\dfrac{4.0345}{9.0121 - 9.011} + \\lg 10.00 + 58.5 =$（        ），$666.30\\times 50\\div 0.100 =$（        ）。",
        "options": [], "auto_key": [],
        "answer": "可靠；$4\\times 10^3$；$3.3\\times 10^5$（或 $33\\times 10^4$）\n解析：与习题课一、13 完全一致，注意减法 $9.0121-9.011=0.001$ 只有 1 位有效数字！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、4",
        "text": "下面是错误的结果表达式 $m = (75.380\\pm 0.5)\\text{ kg}$，请改正：（        ）。",
        "options": [], "auto_key": [],
        "answer": "$m = (75.4\\pm 0.5)\\text{ kg}$\n解析：测量值小数位必须与不确定度末位对齐。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.3 测量结果表达式 5 大禁区"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、5",
        "text": "$50$ 分度的游标卡尺的仪器误差是（        ），$20$ 分度的游标卡尺估读误差是（        ）。",
        "options": [], "auto_key": [],
        "answer": "$0.02\\text{ mm}$；$0$\n解析：游标卡尺属于不可估读仪器，仪器误差等于最小分度（$50$ 分度为 $0.02\\text{ mm}$），估读误差恒为 $0$！千万别漏写单位 `mm`！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、9",
        "text": "在满足测量条件下，用米尺测量某一长度 $L$ 约为 $66.6\\text{ mm}$，若用游标最小分度为 $0.05\\text{ mm}$ 的游标卡尺来测量，有效数字应有（        ）位，若用最小分度为 $0.01\\text{ mm}$ 螺旋测微计来测量，则有效数字应有（        ）位。",
        "options": [], "auto_key": [],
        "answer": "4；5\n解析：$66.60\\text{ mm}$（4 位）；$66.600\\text{ mm}$（5 位）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、4",
        "text": "下列测量结果正确的表达式是（ ）。",
        "options": [
            {"label": "A", "text": "$T=(10.5\\pm 0.9)\\;{}^\\circ\\text{C}$"},
            {"label": "B", "text": "$I=900\\pm 20$"},
            {"label": "C", "text": "$A=(850\\pm 0.9)\\text{ mA}$"},
            {"label": "D", "text": "$Y=(7.960\\pm 0.110)\\times 10^{11}\\text{ Pa}$"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：B 缺单位和括号；C 末位未对齐（个位 vs 小数点后 1 位）；D 不确定度 $0.110$ 写成了 **3 位**有效数字（不确定度最多 2 位！）；**A 完全规范！**",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.3 测量结果表达式 5 大禁区"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、5",
        "text": "某物体的质量为 $60.966\\text{ g}$，若用测量范围为 $0\\sim 200\\text{ g}$、最小分度为 $0.02\\text{ g}$ 的数字电子秤来称量，其值为（ ）。",
        "options": [
            {"label": "A", "text": "$60.966\\text{ g}$"},
            {"label": "B", "text": "$60.97\\text{ g}$"},
            {"label": "C", "text": "$60.96\\text{ g}$"},
            {"label": "D", "text": "$60.9660\\text{ g}$"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：数显电子秤无估读，必为最小分度 $0.02\\text{ g}$ 的整数倍，故显示 $60.96\\text{ g}$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、8",
        "text": "用一个准确度级别 $0.5$ 级、量程 $15\\text{ mA}$、最小刻度 $0.1\\text{ mA}$ 的指针式电流表，测量大小约为 $12\\text{ mA}$ 的电流，其仪器误差是（ ）。",
        "options": [
            {"label": "A", "text": "$0.06\\text{ mA}$"},
            {"label": "B", "text": "$0.075\\text{ mA}$"},
            {"label": "C", "text": "$0.020\\text{ mA}$"},
            {"label": "D", "text": "$0.050\\text{ mA}$"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析：$\\Delta_{\\text{仪}} = \\text{量程}\\times\\text{级别}\\% = 15\\times 0.5\\% = 0.075\\text{ mA}$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、3",
        "text": "结果的数字表示中，由（        ）位可靠数字加（        ）位可疑数字，便组成了有效数字。被测量的有效数字位数由被测量的（        ）和仪器的（        ）共同决定。",
        "options": [], "auto_key": [],
        "answer": "若干；1；大小；误差（准确度/精度/不确定度）\n解析：24-25 期末真题第 3 题，4 空共 8 分！",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、4",
        "text": "偶然误差、仪器误差、估读误差、所有不确定度分量及合成不确定度、相对不确定度，有效数字有（        ）位。",
        "options": [], "auto_key": [],
        "answer": "1（答“1 到 2”亦可，24-25 标答写 1）\n解析：误差和不确定度一般只保留 1 位（首位为 1、2 时有时可保留 2 位）有效数字。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、5",
        "text": "$50$ 分度的游标卡尺最小分度值是 $0.02\\text{ mm}$，它的仪器误差是（        ）$\\text{mm}$，在满足其正常使用条件的情况下，它的估读误差是（        ）$\\text{mm}$，B 类不确定度是（        ）$\\text{mm}$。",
        "options": [], "auto_key": [],
        "answer": "$0.02$；$0$；$0.01$（或 $0.012$）\n解析：$u_B = \\dfrac{\\Delta_{\\text{仪}}}{\\sqrt{3}} = \\dfrac{0.02}{\\sqrt{3}} \\approx 0.0115\\text{ mm}$，取 1 位为 $0.01$，取 2 位为 $0.012$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、6",
        "text": "遵循有效数字的运算法则，计算 $657.89\\times 20\\div 0.00100 =$（        ）。",
        "options": [], "auto_key": [],
        "answer": "$1.3\\times 10^7$\n解析：$657.89\\times 20\\div 0.00100 = 13157800$，其中 $20$ 有 **2 位**有效数字（最少），故保留 2 位写作科学计数法 $1.3\\times 10^7$。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.3 有效数字定义、读数与运算规则"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、2",
        "text": "指针电表精度等级的含义是（ ）。",
        "options": [
            {"label": "A", "text": "最大误差与量程之比的百分数的分子表示。"},
            {"label": "B", "text": "B 类不确定度与量程之比的百分数的分子表示。"},
            {"label": "C", "text": "被测值相对误差的百分数的分子表示。"},
            {"label": "D", "text": "最大误差与示值之比的百分数的分子表示。"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：由 $\\Delta_{\\text{仪}} = \\text{量程}\\times K\\%$ 反推，$K = \\dfrac{\\Delta_{\\text{max}}}{\\text{量程}}\\times 100$，即最大误差与量程之比的百分数的分子。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、3",
        "text": "钢卷尺的最小分度为 $1\\text{ mm}$，生产厂家给出了其仪器误差计算公式：$\\Delta_{\\text{仪}} = (L\\times 0.2 + 0.3)\\text{ mm}$，其中 $L$ 是测量值，以 $\\text{m}$ 为单位，那么（ ）。",
        "options": [
            {"label": "A", "text": "钢卷尺的仪器误差是 $0.5\\text{ mm}$。"},
            {"label": "B", "text": "钢卷尺的估读误差是 $0.1\\text{ mm}$。"},
            {"label": "C", "text": "钢卷尺的仪器误差与被测量大小有关。"},
            {"label": "D", "text": "钢卷尺的估读误差与被测量大小有关。"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：公式中直接含测量值 $L$，故仪器误差与被测量大小有关（C 对）；钢卷尺估读误差为最小分度 $/5 = 0.2\\text{ mm}$（B、D 错）。",
        "note_file": "01-测量误差与有效数字速查.md", "note_section": "1.2 常见仪器的仪器误差与估读误差"
    },
    {
        "module": "有效数字与读数", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、4",
        "text": "选出正确的结果表达式（ ）。",
        "options": [
            {"label": "A", "text": "$V = 5.34\\pm 0.05$"},
            {"label": "B", "text": "$P = (1.74\\pm 0.09)\\times 10^{11}\\text{ Pa}$"},
            {"label": "C", "text": "$T = (41.63\\pm 0.2)\\;{}^\\circ\\text{C}$"},
            {"label": "D", "text": "$\\theta = 117{}^\\circ 42'\\pm 3'$"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析：A 无括号无单位；C 未对齐（2 位 vs 1 位）；D 无括号；**B 括号、对齐、统一指数、单位全部正确！**",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.3 测量结果表达式 5 大禁区"
    },

    # ==========================================================================
    # MODULE 3: 不确定度合成与传递 (17 题)
    # ==========================================================================
    {
        "module": "不确定度合成与传递", "qtype": "填空题", "source": "习题课母题", "number": "一、8",
        "text": "对同一物理量进行多次测量，测量次数越多，（        ）不确定度越小。",
        "options": [], "auto_key": [],
        "answer": "A 类（统计）\n解析：$u_A = \\sqrt{\\dfrac{\\sum(x_i-\\bar{x})^2}{n(n-1)}}$，随 $n$ 增大而减小；而 B 类不确定度取决于仪器本身，不随测量次数减小。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "填空题", "source": "习题课母题", "number": "一、10",
        "text": "测量结果表达式 $N = \\bar{N}\\pm \\sigma\\;(\\text{单位})$ 表示的物理意义是（        ）。",
        "options": [], "auto_key": [],
        "answer": "被测量的真值包含在区间 $(\\bar{N}-\\sigma,\\; \\bar{N}+\\sigma)$ 内的概率为 $0.683$（$68.3\\%$）\n解析：老师绿底框图第 1 点与第 4 点核心原话！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "填空题", "source": "习题课母题", "number": "一、18",
        "text": "测得单摆 $100$ 个周期的时间 $t$ 求周期 $T$，已知 $t$ 的仪器误差为 $0.5\\text{ s}$，不存在估读误差，则 $T$ 的 B 类不确定度为（        ）。",
        "options": [], "auto_key": [],
        "answer": "$0.003\\text{ s}$（或 $2.9\\times 10^{-3}\\text{ s}$）\n解析：$T = t/100$，先算 $u_{Bt} = \\dfrac{0.5}{\\sqrt{3}} \\approx 0.2887\\text{ s}$，由 $N=kA \\implies \\sigma_N = |k|\\sigma_A$，得 $u_{BT} = \\dfrac{0.2887}{100} = 0.00289\\text{ s} \\approx 0.003\\text{ s}$（累积放大法把仪器误差缩小了 100 倍！）。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "不确定度合成与传递", "qtype": "填空题", "source": "习题课母题", "number": "一、23",
        "text": "单次测量中必然具有（        ）不确定度。",
        "options": [], "auto_key": [],
        "answer": "B 类（非统计）\n解析：单次测量没有 A 类不确定度（$n-1=0$ 无意义），一定具有 B 类不确定度！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "习题课母题", "number": "二、7",
        "text": "对于间接测量量 $N = \\dfrac{x-y}{x+y}$，正确的不确定度传递关系是（ ）。",
        "options": [
            {"label": "A", "text": "$\\sigma_N = \\dfrac{2}{(x+y)^2}\\sqrt{x^2\\sigma_x^2 + y^2\\sigma_y^2}$"},
            {"label": "B", "text": "$\\sigma_N = \\dfrac{1}{(x+y)^2}\\sqrt{x^2\\sigma_x^2 + y^2\\sigma_y^2}$"},
            {"label": "C", "text": "$\\sigma_N = \\dfrac{2}{(x+y)^2}\\sqrt{x^2\\sigma_y^2 + y^2\\sigma_x^2}$"},
            {"label": "D", "text": "$\\sigma_N = \\dfrac{1}{(x+y)^2}\\sqrt{x^2\\sigma_y^2 + y^2\\sigma_x^2}$"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：直接求偏导！\n$$\\frac{\\partial N}{\\partial x} = \\frac{(x+y)-(x-y)}{(x+y)^2} = \\frac{2y}{(x+y)^2},\\quad \\frac{\\partial N}{\\partial y} = \\frac{-(x+y)-(x-y)}{(x+y)^2} = \\frac{-2x}{(x+y)^2}$$\n代入 $\\sigma_N = \\sqrt{\\left(\\frac{\\partial N}{\\partial x}\\right)^2\\sigma_x^2 + \\left(\\frac{\\partial N}{\\partial y}\\right)^2\\sigma_y^2} = \\dfrac{2}{(x+y)^2}\\sqrt{y^2\\sigma_x^2 + x^2\\sigma_y^2}$，注意 $y$ 配 $\\sigma_x$、$x$ 配 $\\sigma_y$，选 **C**！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "习题课母题", "number": "二、11",
        "text": "对于间接测量量 $Z = \\dfrac{1}{2}Y^3 - X$，正确的不确定度传递关系是（ ）。",
        "options": [
            {"label": "A", "text": "$\\sqrt{\\dfrac{9}{4}Y^3\\sigma_Y^2 + \\sigma_X^2}$"},
            {"label": "B", "text": "$\\sqrt{\\dfrac{9}{4}Y^4\\sigma_Y^2 + \\sigma_X^2}$"},
            {"label": "C", "text": "$\\sqrt{\\dfrac{3}{2}Y^4\\sigma_Y^2 + \\sigma_X^2}$"},
            {"label": "D", "text": "$\\sqrt{\\dfrac{3}{2}Y^3\\sigma_Y^2 + \\sigma_X^2}$"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析（23-24 期末单选 10 原题）：$\\dfrac{\\partial Z}{\\partial Y} = \\dfrac{3}{2}Y^2$，平方为 $\\dfrac{9}{4}Y^4$；$\\dfrac{\\partial Z}{\\partial X} = -1$，平方为 $1$。故 $\\sigma_Z = \\sqrt{\\dfrac{9}{4}Y^4\\sigma_Y^2 + \\sigma_X^2}$！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "习题课母题", "number": "二、12",
        "text": "由仪器误差引起的不确定度若按公式 $u_{\\Delta_{\\text{仪}}} = \\Delta_{\\text{仪}}/\\sqrt{3}$ 进行计算，这表明仪器误差遵循（ ）。",
        "options": [
            {"label": "A", "text": "均匀分布"},
            {"label": "B", "text": "三角分布"},
            {"label": "C", "text": "正态分布"},
            {"label": "D", "text": "洛伦兹分布"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析（23-24 期末单选 6 原题）：均匀分布（矩形分布）的包含因子 $k = \\sqrt{3}$；三角分布是 $\\sqrt{6}$；正态分布是 $3$。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、1",
        "text": "已知 $Y = X_1 - 2X_2 + 3X_3$，直接测量量 $X_1, X_2, X_3$ 的不确定度分别为 $\\sigma_{X_1}, \\sigma_{X_2}, \\sigma_{X_3}$，则间接测量量的不确定度 $\\sigma_Y =$（        ）。",
        "options": [], "auto_key": [],
        "answer": "$\\sqrt{\\sigma_{X_1}^2 + 4\\sigma_{X_2}^2 + 9\\sigma_{X_3}^2}$\n解析：偏导分别为 $1, -2, 3$，平方后系数为 $1, 4, 9$（**千万别写成 $2\\sigma_{X_2}^2 + 3\\sigma_{X_3}^2$！** 23-24 标答上老师还专门用红笔把印刷错的 2、3 改成了 4、9！）。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "不确定度合成与传递", "qtype": "填空题", "source": "23-24期末A卷", "number": "一、6",
        "text": "通常可以通过（        ）方法来计算的不确定度称为 A 类不确定度，单次测量不存在（        ）类不确定度。",
        "options": [], "auto_key": [],
        "answer": "统计；A\n解析：A 类 = 统计方法；B 类 = 非统计方法。单次测量不存在 A 类不确定度。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、2",
        "text": "对某一物体进行单次测量，一定具有（ ）。",
        "options": [
            {"label": "A", "text": "A 类不确定度"},
            {"label": "B", "text": "最小误差"},
            {"label": "C", "text": "A 类和 B 类不确定度"},
            {"label": "D", "text": "B 类不确定度"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：单次测量无 A 类不确定度，但只要用仪器测量就一定有 B 类不确定度。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、6",
        "text": "由仪器误差引入的不确定度若按公式 $u_{\\Delta_{\\text{仪}}} = \\Delta_{\\text{仪}}/\\sqrt{3}$ 进行计算，这表明仪器误差遵从（ ）。",
        "options": [
            {"label": "A", "text": "均匀分布"},
            {"label": "B", "text": "三角分布"},
            {"label": "C", "text": "正态分布"},
            {"label": "D", "text": "洛伦兹分布"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：均匀分布对应除以 $\\sqrt{3}$。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、7",
        "text": "选出下列说法中的正确者（ ）。",
        "options": [
            {"label": "A", "text": "对被测量进行重复测量时，常用多次测量来减少测量结果的系统误差。"},
            {"label": "B", "text": "已知测量某电压结果为：$U=(1.386\\pm 0.008)\\text{ V}$，表示测量电压真值位于区间 $(1.378\\sim 1.394)\\text{ V}$ 之间的可能性很大。"},
            {"label": "C", "text": "偶然误差即为统计不确定度，系统误差即为非统计不确定度。"},
            {"label": "D", "text": "单次测量一定有仪器误差和估读误差。"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析：A 错（多次测量只能减小偶然误差，不能减小系统误差）；C 错（A/B 类不确定度按评定方法分类，与系统/偶然误差并非一一对应）；D 错（数显仪器或游标卡尺无估读误差）；**B 正确**（包含概率 $68.3\\%$，说明真值位于该区间可能性较大）。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、10",
        "text": "对于间接测量量 $Z = \\dfrac{1}{2}Y^3 - X$，正确的不确定度传递关系是（ ）。",
        "options": [
            {"label": "A", "text": "$\\sqrt{\\dfrac{9}{4}Y^3\\sigma_Y^2 + \\sigma_X^2}$"},
            {"label": "B", "text": "$\\sqrt{\\dfrac{9}{4}Y^4\\sigma_Y^2 + \\sigma_X^2}$"},
            {"label": "C", "text": "$\\sqrt{\\dfrac{3}{2}Y^4\\sigma_Y^2 + \\sigma_X^2}$"},
            {"label": "D", "text": "$\\sqrt{\\dfrac{3}{2}Y^3\\sigma_Y^2 + \\sigma_X^2}$"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析：$\\frac{\\partial Z}{\\partial Y} = \\frac{3}{2}Y^2 \\implies (\\frac{\\partial Z}{\\partial Y})^2 = \\frac{9}{4}Y^4$。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、1",
        "text": "在不确定度的分类中，以下哪一种情况带来的误差是用 A 类不确定度评估？（ ）",
        "options": [
            {"label": "A", "text": "天平砝码不准确。"},
            {"label": "B", "text": "天平标尺刻度失准。"},
            {"label": "C", "text": "天平横梁左右臂长不等臂。"},
            {"label": "D", "text": "天平读数值的变动性。"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：A、B、C 都是固定的仪器误差，无法用多次测量统计出；只有 D（读数值的随机变动性）用统计方法评定，属于 A 类不确定度！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.1 老师黑板核心总框架"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、5",
        "text": "对于函数关系 $z = \\dfrac{x^2+y^2}{x^2-y^2}$，其相对不确定度传递公式是（ ）。",
        "options": [
            {"label": "A", "text": "$\\dfrac{\\sigma_z}{z} = 4\\sqrt{\\dfrac{x^2y^4\\sigma_x^2 + x^4y^2\\sigma_y^2}{(x^4-y^4)^2}}$"},
            {"label": "B", "text": "$\\dfrac{\\sigma_z}{z} = 4\\sqrt{\\dfrac{x^4y^2\\sigma_x^2 + x^2y^4\\sigma_y^2}{(x^4-y^4)^2}}$"},
            {"label": "C", "text": "$\\dfrac{\\sigma_z}{z} = 4\\sqrt{\\dfrac{x^4y^2\\sigma_x^2 + x^2y^4\\sigma_y^2}{(x^2-y^2)^2}}$"},
            {"label": "D", "text": "$\\dfrac{\\sigma_z}{z} = 4\\sqrt{\\dfrac{x^2y^4\\sigma_x^2 + x^4y^2\\sigma_y^2}{(x^2-y^2)^2}}$"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：取对数微分！$\\ln z = \\ln(x^2+y^2) - \\ln(x^2-y^2)$：\n$$\\frac{\\partial\\ln z}{\\partial x} = \\frac{2x}{x^2+y^2} - \\frac{2x}{x^2-y^2} = \\frac{-4xy^2}{x^4-y^4}$$\n$$\\frac{\\partial\\ln z}{\\partial y} = \\frac{2y}{x^2+y^2} + \\frac{2y}{x^2-y^2} = \\frac{4x^2y}{x^4-y^4}$$\n平方相加开根号得 $\\dfrac{\\sigma_z}{z} = 4\\sqrt{\\dfrac{x^2y^4\\sigma_x^2 + x^4y^2\\sigma_y^2}{(x^4-y^4)^2}}$，选 **A**！",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },
    {
        "module": "不确定度合成与传递", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、9",
        "text": "对于间接测量量 $Z = Y^3 - X^2$，正确的不确定度传递关系是（ ）。",
        "options": [
            {"label": "A", "text": "$\\sigma_Z = 3Y^2\\sigma_Y - \\sigma_X$"},
            {"label": "B", "text": "$\\sigma_Z = 3Y^2\\sigma_Y + 2X\\sigma_X$"},
            {"label": "C", "text": "$\\sigma_Z = \\sqrt{9Y^4\\sigma_X^2 + 4X^2\\sigma_Y^2}$"},
            {"label": "D", "text": "$\\sigma_Z = \\sqrt{9Y^4\\sigma_Y^2 + 4X^2\\sigma_X^2}$"}
        ],
        "auto_key": ["D"],
        "answer": "D\n解析：$\\frac{\\partial Z}{\\partial Y} = 3Y^2,\\; \\frac{\\partial Z}{\\partial X} = -2X$，平方和开根号得 $\\sigma_Z = \\sqrt{9Y^4\\sigma_Y^2 + 4X^2\\sigma_X^2}$（注意看清 C 选项把 $\\sigma_X$ 和 $\\sigma_Y$ 写反了！）。",
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.2 常用间接不确定度传递公式表"
    },

    # ==========================================================================
    # MODULE 4: 不确定度综合大题 (3 道完整 18-20 分压轴大题)
    # ==========================================================================
    {
        "module": "不确定度综合大题", "qtype": "计算题", "source": "习题课母题", "number": "三、1 (20分)",
        "text": (
            "用 $50$ 分度游标卡尺测正立方体的边长 $L$（数据如下），求立方体的体积 $V\\;(V=L^3)$ 及测量结果表达式（仪器误差视为均匀分布）。（20 分）\n\n"
            "| 次数 $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| $L_i\\;(\\text{mm})$ | 142.32 | 142.72 | 142.90 | 142.48 | 142.84 | 142.14 | 142.06 | 142.82 | 142.26 | 142.30 |\n\n"
            "请按步完整作答（写出公式、数据代入、结果与单位）：\n"
            "(1) 计算边长 $L$ 的平均值 $\\bar{L}$（2 分）；\n"
            "(2) 计算体积 $V$（2 分）；\n"
            "(3) 计算 $L$ 的 A 类不确定度 $u_{AL}$（3 分）；\n"
            "(4) 计算 $L$ 的 B 类不确定度 $u_{BL}$（3 分）；\n"
            "(5) 计算 $L$ 的合成不确定度 $\\sigma_L$（2 分）；\n"
            "(6) 计算 $V$ 的相对不确定度 $\\sigma_V/V$（4 分）；\n"
            "(7) 计算 $V$ 的不确定度 $\\sigma_V$（2 分）；\n"
            "(8) 写出 $V$ 的结果表达式（2 分）。"
        ),
        "options": [], "auto_key": [],
        "answer": (
            f"### 标准分步解析（已由 Python 精确验算）\n\n"
            f"(1) **边长平均值**：\n"
            f"$$\\bar{{L}} = \\frac{{1}}{{10}}\\sum_{{i=1}}^{{10}} L_i = \\frac{{142.32 + 142.72 + \\cdots + 142.30}}{{10}} = {ex1_mean:.2f}\\text{{ mm}}$$（精确值为 `{ex1_mean:.3f} mm`）\n\n"
            f"(2) **体积最佳值**：\n"
            f"$$V = \\bar{{L}}^3 = ({ex1_mean:.2f})^3 = {ex1_V/1e6:.4f}\\times 10^6\\text{{ mm}}^3$$（5 位有效数字）\n\n"
            f"(3) **$L$ 的 A 类不确定度**：\n"
            f"$$u_{{AL}} = \\sqrt{{\\frac{{\\sum_{{i=1}}^{{10}}(L_i - \\bar{{L}})^2}}{{10\\times(10-1)}}}} = {ex1_ua:.4f}\\text{{ mm}} \\approx 0.10\\text{{ mm}} \\text{{（或 }}0.1\\text{{ mm）}}$$\n\n"
            f"(4) **$L$ 的 B 类不确定度**（50 分度游标卡尺 $\\Delta_{{\\text{{仪}}}} = 0.02\\text{{ mm}}$，**无估读误差** $\\Delta_{{\\text{{估}}}} = 0$）：\n"
            f"$$u_{{BL}} = \\frac{{\\Delta_{{\\text{{仪}}}}}}{{\\sqrt{{3}}}} = \\frac{{0.02}}{{\\sqrt{{3}}}} = 0.0115\\text{{ mm}} \\approx 0.01\\text{{ mm}} \\text{{（或 }}0.012\\text{{ mm）}}$$\n\n"
            f"(5) **$L$ 的合成不确定度**：\n"
            f"$$\\sigma_L = \\sqrt{{u_{{AL}}^2 + u_{{BL}}^2}} = \\sqrt{{({ex1_ua:.3f})^2 + (0.0115)^2}} = {ex1_sigL:.4f}\\text{{ mm}} \\approx 0.10\\text{{ mm}} \\text{{（或 }}0.1\\text{{ mm）}}$$\n\n"
            f"(6) **$V$ 的相对不确定度**（由 $V=L^3$，套用 $N=A^p$ 传递公式）：\n"
            f"$$\\frac{{\\sigma_V}}{{V}} = 3\\frac{{\\sigma_L}}{{\\bar{{L}}}} = 3\\times\\frac{{{ex1_sigL:.3f}}}{{{ex1_mean:.2f}}} = {ex1_relV*100:.2f}\\% \\text{{（约 }}0.21\\% \\text{{ 或 }}0.2\\%\\text{{）}}$$\n\n"
            f"(7) **$V$ 的绝对不确定度**：\n"
            f"$$\\sigma_V = \\frac{{\\sigma_V}}{{V}}\\times V = {ex1_relV:.5f} \\times {ex1_V/1e6:.4f}\\times 10^6 = {ex1_sigV/1e3:.2f}\\times 10^3\\text{{ mm}}^3 \\approx 6\\times 10^3\\text{{ mm}}^3$$\n\n"
            f"(8) **$V$ 的结果表达式**（末位对齐、统一指数、加括号、写单位！）：\n"
            f"$$V = (2.893 \\pm 0.006)\\times 10^6\\text{{ mm}}^3 \\quad (P=0.683)$$"
        ),
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.4 综合大题 7–8 步满分答题模板"
    },
    {
        "module": "不确定度综合大题", "qtype": "计算题", "source": "23-24期末A卷", "number": "三、1 (20分)",
        "text": (
            "通过测定直径 $d$ 以及质量 $M$ 来获取铅球的密度 $\\rho = \\dfrac{6M}{\\pi d^3}$。用 $50$ 分度游标卡尺测量直径，十次测量数据如下表所示（单位：$\\text{mm}$）；质量 $M = (382.34\\pm 0.05)\\text{ g}$，求铅球的密度 $\\rho$ 及其结果表达式。（20 分）\n\n"
            "| 次数 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| $d_i\\;(\\text{mm})$ | 40.50 | 40.52 | 40.48 | 40.52 | 40.56 | 40.52 | 40.50 | 40.48 | 40.46 | 40.52 |\n\n"
            "(1) 求铅球直径 $d$ 的平均值（2 分）；\n"
            "(2) 求铅球的密度 $\\rho$（2 分）；\n"
            "(3) 求直径 $d$ 的 A 类不确定度（3 分）；\n"
            "(4) 求直径 $d$ 的 B 类不确定度（3 分）；\n"
            "(5) 求直径 $d$ 的合成不确定度（2 分）；\n"
            "(6) 求密度 $\\rho$ 的相对不确定度（4 分）；\n"
            "(7) 求密度 $\\rho$ 的绝对不确定度（2 分）；\n"
            "(8) 写出密度 $\\rho$ 的结果表达式（2 分）。"
        ),
        "options": [], "auto_key": [],
        "answer": (
            "### 23-24 官方参考答案 & 阅卷扣分红线\n\n"
            "(1) $\\bar{d} = \\dfrac{1}{10}(d_1 + \\cdots + d_{10}) = \\dfrac{40.50 + \\cdots + 40.52}{10} = 40.51\\text{ mm}$（精确 $40.506\\text{ mm}$）\n\n"
            "(2) $\\rho = \\dfrac{6M}{\\pi \\bar{d}^3} = \\dfrac{6\\times 382.34}{\\pi \\times 40.51^3} = 1.098\\times 10^{-2}\\text{ g/mm}^3 = 1.098\\times 10^4\\text{ kg/m}^3$\n\n"
            "(3) $u_{Ad} = \\sqrt{\\dfrac{\\sum_{i=1}^{10}(d_i-\\bar{d})^2}{10(10-1)}} = 0.009\\text{ mm} \\approx 0.01\\text{ mm}$（标答写 $0.01\\text{ mm}$ 或 $0.013\\text{ mm}$）\n\n"
            "(4) 由于 $50$ 分度游标卡尺**没有估读误差**，$u_{Bd}$ 只包含仪器误差：$$u_{Bd} = \\frac{1}{\\sqrt{3}}\\Delta_{\\text{仪}} = \\frac{1}{\\sqrt{3}}\\times 0.02 = 0.01\\text{ mm}$$\n\n"
            "(5) $\\sigma_d = \\sqrt{u_{Ad}^2 + u_{Bd}^2} = \\sqrt{0.01^2 + 0.01^2} = 0.014\\text{ mm} \\approx 0.01\\text{ mm}$\n\n"
            "(6) 相对不确定度：$$\\frac{\\sigma_\\rho}{\\rho} = \\sqrt{\\left(\\frac{\\sigma_M}{M}\\right)^2 + \\left(3\\frac{\\sigma_d}{\\bar{d}}\\right)^2} = \\sqrt{(0.013\\%)^2 + (3\\times 0.025\\%)^2} = 0.076\\%$$\n\n"
            "(7) 绝对不确定度：$$\\sigma_\\rho = \\frac{\\sigma_\\rho}{\\rho}\\times \\rho = 0.076\\%\\times 1.098\\times 10^4 = 8\\text{ kg/m}^3 \\text{（或 }8\\times 10^{-6}\\text{ g/mm}^3\\text{）}$$\n\n"
            "(8) 结果表达式：$$\\rho = (10980 \\pm 8)\\text{ kg/m}^3 \\quad \\text{或} \\quad (1.0980\\pm 0.0008)\\times 10^4\\text{ kg/m}^3$$\n\n"
            "> ⚠️ **扣分规则**：不传递计算错误；无单位、有效数字错误、无代入数据、无公式各扣 1 分，不重复扣分。"
        ),
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.4 综合大题 7–8 步满分答题模板"
    },
    {
        "module": "不确定度综合大题", "qtype": "计算题", "source": "24-25期末A卷", "number": "三、3 (18分)",
        "text": (
            "用最小分度值 $1\\text{ mm}$ 的**塑料米尺**测立方体的边长 $L$（数据如下），求立方体的体积 $V\\;(V=L^3)$。（18 分）\n\n"
            "| 次数 $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| $L_i\\;(\\text{mm})$ | 112.3 | 112.7 | 114.0 | 112.5 | 113.4 | 111.8 | 112.1 | 112.8 | 111.0 | 112.3 |\n\n"
            "(1) 计算边长 $L$ 的平均值 $\\bar{L}$（2 分）；\n"
            "(2) 计算体积 $V$（2 分）；\n"
            "(3) 计算 $L$ 的 A 类不确定度 $u_{A\\bar{L}}$（3 分）；\n"
            "(4) 计算 $L$ 的 B 类不确定度 $u_{B\\bar{L}}$（3 分）；\n"
            "(5) 计算 $L$ 的合成不确定度 $\\sigma_{\\bar{L}}$（3 分）；\n"
            "(6) 计算 $V$ 的不确定度 $\\sigma_V$（3 分）；\n"
            "(7) 写出 $V$ 的结果表达式（2 分）。"
        ),
        "options": [], "auto_key": [],
        "answer": (
            "### 24-25 官方参考答案（⚠️ 特别注意塑料米尺的 B 类不确定度！）\n\n"
            "(1) $\\bar{L} = \\dfrac{1}{10}\\sum_{i=1}^{10} L_i = 112.5\\text{ mm}$（或 $112.49\\text{ mm}$，4 位或 5 位均给分）\n\n"
            "(2) $V = \\bar{L}^3 = 1.424\\times 10^6\\text{ mm}^3$（或 $1.4234\\times 10^6\\text{ mm}^3$）\n\n"
            "(3) $u_{A\\bar{L}} = \\sqrt{\\dfrac{\\sum_{i=1}^{10}(L_i-\\bar{L})^2}{10(10-1)}} = 0.26\\text{ mm} \\approx 0.3\\text{ mm}$（1 到 3 位均给分）\n\n"
            "(4) **重点坑点！** 塑料米尺是**可估读仪器**：$\\Delta_{\\text{仪}} = \\text{最小分度}/2 = 0.5\\text{ mm}$，$\\Delta_{\\text{估}} = \\text{最小分度}/5 = 0.2\\text{ mm}$（仪器误差和估读误差代入各占 1 分！）：\n"
            "$$u_{B\\bar{L}} = \\sqrt{\\left(\\frac{0.5}{\\sqrt{3}}\\right)^2 + \\left(\\frac{0.2}{\\sqrt{3}}\\right)^2} = 0.31\\text{ mm} \\approx 0.3\\text{ mm}$$\n\n"
            "(5) $\\sigma_{\\bar{L}} = \\sqrt{u_{A\\bar{L}}^2 + u_{B\\bar{L}}^2} = \\sqrt{0.3^2 + 0.3^2} = 0.4\\text{ mm}$（或 $0.42\\text{ mm}$）\n\n"
            "(6) $\\sigma_V = 3\\bar{L}^2\\sigma_{\\bar{L}} = 2\\times 10^4\\text{ mm}^3$（或 $1.5\\times 10^4\\text{ mm}^3$；也可用 $\\sigma_V/V = 3\\sigma_{\\bar{L}}/\\bar{L}$ 再乘 $V$）\n\n"
            "(7) 结果表达式：\n"
            "$$V = (1.42 \\pm 0.02)\\times 10^6\\text{ mm}^3 \\quad \\text{或} \\quad V = (1.423 \\pm 0.015)\\times 10^6\\text{ mm}^3$$"
        ),
        "note_file": "02-不确定度框架与传递公式.md", "note_section": "2.4 综合大题 7–8 步满分答题模板"
    },

    # ==========================================================================
    # MODULE 5: 最小二乘法与回归 (7 题)
    # ==========================================================================
    {
        "module": "最小二乘法与回归", "qtype": "填空题", "source": "习题课母题", "number": "一、19",
        "text": "最小二乘法的中间计算过程不宜使用有效数字的运算法则，否则会引入较大的（        ）误差。",
        "options": [], "auto_key": [],
        "answer": "计算（截断）\n解析：因为分母 $\\bar{x}^2 - \\overline{x^2}$ 和分子都是两个相近大数相减，过早修约会导致有效数字大量丢失，引入极大计算误差！",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.1 最小二乘法（线性回归"
    },
    {
        "module": "最小二乘法与回归", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、9",
        "text": "用最小二乘法求线性关系 $y = a + bx$，系数 $a$ 和 $b$ 的最佳值是：能使各次测量误差的（        ）为最小的那个值。",
        "options": [], "auto_key": [],
        "answer": "平方和\n解析：最小二乘法（Least Squares）的定义：使残差平方和 $\\sum (y_i - a - bx_i)^2$ 取最小值。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.1 最小二乘法（线性回归"
    },
    {
        "module": "最小二乘法与回归", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、10",
        "text": "用最小二乘法求线性关系 $y = a + bx$ 中系数 $a$ 和 $b$，以下正确的说法是（ ）。",
        "options": [
            {"label": "A", "text": "中间计算过程严格按照有效数字规则，有效数字不多保留。"},
            {"label": "B", "text": "截距 $a$ 的单位与 $y$ 相同，斜率 $b$ 没有单位。"},
            {"label": "C", "text": "$a$ 的最后 $1$ 位与 $y$ 对齐，$b$ 的有效位数与首尾两组数求得的斜率 $b'$ 的有效位数相同。"},
            {"label": "D", "text": "相关系数为 $0.598$，表示 $y$ 和 $x$ 线性关系良好。"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：这道 24-25 真题完美考遍老师提醒的所有最小二乘要点！A 错（中间不适用有效数字规则，应多保留 5–6 位）；B 错（斜率 $b$ 单位为 $y\\text{ 单位}/x\\text{ 单位}$）；D 错（$|r|=0.598$ 线性关系很差）；**C 完全正确！**",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.1 最小二乘法（线性回归"
    },
    {
        "module": "最小二乘法与回归", "qtype": "计算题", "source": "习题课母题", "number": "三、2 (15分)",
        "text": (
            "某金属的电阻 $R_t$ 和温度 $t$ 的函数关系为：$R_t = R_0 + kt$，测得数据如表所示。\n"
            "(1) 用最小二乘法求出 $R_0, k$ 并写出函数关系式（9 分）；(2) 作出 $R_t - t$ 关系曲线图（6 分）。\n\n"
            "| 次数 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| 温度 $t\\;( {}^\\circ\\text{C})$ | 0.0 | 5.0 | 10.0 | 15.0 | 20.0 | 25.0 | 30.0 | 35.0 | 40.0 | 45.0 |\n"
            "| 电阻 $R_t\\;(\\Omega)$ | 10.20 | 10.35 | 10.51 | 10.64 | 10.79 | 10.94 | 11.08 | 11.22 | 11.36 | 11.53 |\n\n"
            "附公式：$a = \\dfrac{\\bar{x}\\cdot\\overline{xy} - \\bar{y}\\cdot\\overline{x^2}}{\\bar{x}^2 - \\overline{x^2}},\\quad b = \\dfrac{\\bar{x}\\cdot\\bar{y} - \\overline{xy}}{\\bar{x}^2 - \\overline{x^2}} = \\dfrac{\\bar{y}-a}{\\bar{x}}$\n"
            "请依次计算：(1) $\\bar{t}$；(2) $\\overline{R_t}$；(3) $\\overline{tR_t}$；(4) $\\overline{t^2}$；(5) $R_0$；(6) $k$；(7) $R_t - t$ 函数表达式；(8) 作图要点。"
        ),
        "options": [], "auto_key": [],
        "answer": (
            f"### 标准分步解析（中间保留 5–6 位，已由 Python 验算）\n\n"
            f"先对应 $y=a+bx$：$x\\leftrightarrow t,\\; y\\leftrightarrow R_t,\\; a\\leftrightarrow R_0,\\; b\\leftrightarrow k$。\n\n"
            f"(1) $\\bar{{t}} = \\dfrac{{1}}{{10}}(0.0 + 5.0 + \\cdots + 45.0) = {ex2_mt:.2f}\\;{{}}^\\circ\\text{{C}}$\n\n"
            f"(2) $\\overline{{R_t}} = \\dfrac{{1}}{{10}}(10.20 + 10.35 + \\cdots + 11.53) = {ex2_mR:.4f}\\;\\Omega$\n\n"
            f"(3) $\\overline{{tR_t}} = \\dfrac{{1}}{{10}}(0.0\\times 10.20 + \\cdots + 45.0\\times 11.53) = {ex2_mtR:.4f}\\;\\Omega\\cdot{{}}^\\circ\\text{{C}}$\n\n"
            f"(4) $\\overline{{t^2}} = \\dfrac{{1}}{{10}}(0.0^2 + 5.0^2 + \\cdots + 45.0^2) = {ex2_mt2:.2f}\\;( {{}}^\\circ\\text{{C}})^2$\n\n"
            f"(5) $R_0 = \\dfrac{{\\bar{{t}}\\,\\overline{{tR_t}} - \\overline{{R_t}}\\,\\overline{{t^2}}}}{{\\bar{{t}}^2 - \\overline{{t^2}}}} = \\dfrac{{{ex2_mt:.2f}\\times {ex2_mtR:.4f} - {ex2_mR:.4f}\\times {ex2_mt2:.2f}}}{{{ex2_mt:.2f}^2 - {ex2_mt2:.2f}}} = {ex2_R0:.5f}\\;\\Omega \\approx 10.21\\;\\Omega$（与 $R_t$ 小数点后 2 位对齐）\n\n"
            f"(6) $k = \\dfrac{{\\overline{{R_t}} - R_0}}{{\\bar{{t}}}} = \\dfrac{{{ex2_mR:.4f} - {ex2_R0:.5f}}}{{{ex2_mt:.2f}}} = {ex2_k:.6f}\\;\\Omega/{{}}^\\circ\\text{{C}} \\approx {ex2_k:.4f}\\;\\Omega/{{}}^\\circ\\text{{C}}$（首尾 $\\frac{{11.53-10.20}}{{45.0-0.0}} = \\frac{{1.33}}{{45.0}}$ 为 3 位有效数字！）\n\n"
            f"(7) 函数表达式：$R_t = 10.21 + {ex2_k:.4f}\\,t\\;(\\Omega)$\n\n"
            f"(8) 作图核对：图名“金属电阻 $R_t$ 与温度 $t$ 的关系图”；横轴 $t\\;( {{}}^\\circ\\text{{C}})$（范围 $0\\sim 50$）；纵轴 $R_t\\;(\\Omega)$（范围 $10.0\\sim 12.0$，原点不必为 $(0,0)$）；描点用 `×`；用直尺画光滑拟合直线使点均匀分布在两侧。"
        ),
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.1 最小二乘法（线性回归"
    },
    {
        "module": "最小二乘法与回归", "qtype": "计算题", "source": "23-24期末A卷", "number": "三、2 (15分)",
        "text": (
            "某金属的电阻 $R_t$ 和温度 $t$ 的函数关系为：$R_t = R_0 + kt$，测得数据如表所示。(1) 用最小二乘法求出该公式的斜率和截距（9 分），(2) 作出 $R_t - t$ 的关系曲线图（6 分）。（请在计算过程中带入数据和公式）\n\n"
            "| 次数 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| 温度 $t\\;( {}^\\circ\\text{C})$ | 5.0 | 10.0 | 15.0 | 20.0 | 25.0 | 30.0 | 35.0 | 40.0 |\n"
            "| 电阻 $R_t\\;(\\Omega)$ | 10.35 | 10.51 | 10.64 | 10.76 | 10.94 | 11.08 | 11.22 | 11.40 |\n\n"
            "附公式：$a = \\dfrac{\\bar{x}\\cdot\\overline{xy} - \\bar{y}\\cdot\\overline{x^2}}{\\bar{x}^2 - \\overline{x^2}},\\quad b = \\dfrac{\\bar{x}\\cdot\\bar{y} - \\overline{xy}}{\\bar{x}^2 - \\overline{x^2}} = \\dfrac{\\bar{y}-a}{\\bar{x}}$\n"
            "依次计算：(1) $\\bar{t}$（1 分）；(2) $\\overline{tR_t}$（1 分）；(3) $\\overline{R_t}$（1 分）；(4) $\\overline{t^2}$（1 分）；(5) $k$（2 分）；(6) $R_0$（2 分）；(7) $R_t - t$ 函数关系式（1 分）；(8) 作 $R_t - t$ 关系曲线图（6 分）。"
        ),
        "options": [], "auto_key": [],
        "answer": (
            "### 23-24 官方参考答案（含红笔批注）\n\n"
            "(1) $\\bar{t} = \\dfrac{1}{8}(5.0 + \\cdots + 40.0) = 22.50\\;{}^\\circ\\text{C}$\n\n"
            "(2) $\\overline{tR_t} = \\dfrac{1}{8}(5.0\\times 10.35 + \\cdots + 40.0\\times 11.40) = 248.48\\;(\\Omega\\cdot{}^\\circ\\text{C})$\n\n"
            "(3) $\\overline{R_t} = \\dfrac{1}{8}(10.35 + \\cdots + 11.40) = 10.8625\\;(\\Omega)$\n\n"
            "(4) $\\overline{t^2} = \\dfrac{1}{8}(5.0^2 + \\cdots + 40.0^2) = 637.5\\;( {}^\\circ\\text{C})^2$\n\n"
            "(5) $R_0 = a = \\dfrac{\\bar{t}\\,\\overline{tR_t} - \\overline{R_t}\\,\\overline{t^2}}{\\bar{t}^2 - \\overline{t^2}} = \\dfrac{22.50\\times 248.48 - 10.8625\\times 637.5}{22.50^2 - 637.5} = 10.1984\\;(\\Omega)$（有效数字 4 位写作 $10.20\\;\\Omega$，或 5–6 位均可）\n\n"
            "(6) $k = b = \\dfrac{\\overline{R_t} - R_0}{\\bar{t}} = \\dfrac{10.8625 - 10.1984}{22.50} = 0.0295\\;(\\Omega/{}^\\circ\\text{C})$（首尾 $\\frac{11.40-10.35}{40.0-5.0}=\\frac{1.05}{35.0}$ 为 **3 位**有效数字！注意原标答印刷成了 `0.29516`，老师红笔纠正为 **`0.0295`**！）\n\n"
            "(7) 函数关系式：$R_t = 10.20 + 0.0295\\,t\\;(\\Omega)$\n\n"
            "(8) 作图扣分细则：无图名、描点不规范（用 `.` 不用 `×`）、无标度、无物理符号及物理单位各扣 1 分。"
        ),
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.1 最小二乘法（线性回归"
    },
    {
        "module": "最小二乘法与回归", "qtype": "计算题", "source": "24-25期末A卷", "number": "三、2 (10分)",
        "text": (
            "某金属的电阻 $R_T$ 和温度 $T$ 的函数关系为：$R_T = R_0 + kT$，测得数据如表所示。用最小二乘法求出 $R_0, k$。（10 分）\n\n"
            "| 次数 | 1 | 2 | 3 | 4 | 5 | 6 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| 温度 $T\\;(\\text{K})$ | 310 | 315 | 320 | 325 | 330 | 335 |\n"
            "| 电阻 $R_T\\;(\\Omega)$ | 11.20 | 11.36 | 11.49 | 11.61 | 11.79 | 11.93 |\n\n"
            "附公式：$a = \\dfrac{\\bar{x}\\cdot\\overline{xy} - \\bar{y}\\cdot\\overline{x^2}}{\\bar{x}^2 - \\overline{x^2}},\\quad b = \\dfrac{\\bar{x}\\cdot\\bar{y} - \\overline{xy}}{\\bar{x}^2 - \\overline{x^2}} = \\dfrac{\\bar{y}-a}{\\bar{x}}$\n"
            "答：(1) 计算 $\\bar{T}$（1 分）；(2) 计算 $\\overline{R_T}$（1 分）；(3) 计算 $\\overline{TR_T}$（1 分）；(4) 计算 $\\overline{T^2}$（1 分）；(5) 计算 $R_0$（3 分）；(6) 计算 $k$（3 分）。"
        ),
        "options": [], "auto_key": [],
        "answer": (
            "### 24-25 官方参考答案（注意中间项必须多保留位数！）\n\n"
            "(1) $\\bar{T} = \\dfrac{1}{6}\\sum T_i = 322.5\\text{ K}$（4 位）\n\n"
            "(2) $\\overline{R_T} = \\dfrac{1}{6}\\sum R_{Ti} = 11.56333\\;\\Omega$（保留 5–7 位，切勿提前修约成 11.56！）\n\n"
            "(3) $\\overline{TR_T} = \\dfrac{1}{6}\\sum T_i R_{Ti} = 3731.283\\text{ K}\\cdot\\Omega$\n\n"
            "(4) $\\overline{T^2} = \\dfrac{1}{6}\\sum T_i^2 = 104079.17\\text{ K}^2$\n\n"
            f"(5) $R_0 = \\dfrac{{\\bar{{T}}\\,\\overline{{TR_T}} - \\overline{{R_T}}\\,\\overline{{T^2}}}}{{\\bar{{T}}^2 - \\overline{{T^2}}}} = \\dfrac{{322.5\\times 3731.2833 - 11.563333\\times 104079.17}}{{322.5^2 - 104079.17}} = {p24_R0:.4f}\\;\\Omega \\approx 2.24\\;\\Omega$（与 $R_T$ 小数点后 2 位对齐；注：原打印版标答有计算笔误，阅卷老师红笔已修正为 $2.23\\sim 2.24\\;\\Omega$）\n\n"
            f"(6) $k = \\dfrac{{\\overline{{R_T}} - R_0}}{{\\bar{{T}}}} = \\dfrac{{11.563333 - {p24_R0:.4f}}}{{322.5}} = {p24_k:.5f}\\;\\Omega/\\text{{K}} \\approx 0.029\\;\\Omega/\\text{{K}}$（首尾 $\\frac{{11.93-11.20}}{{335-310}}=\\frac{{0.73}}{{25}}$ 为 **2 位**有效数字，保留 2 位为 $0.029\\;\\Omega/\\text{{K}}$）。"
        ),
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.1 最小二乘法（线性回归"
    },

    # ==========================================================================
    # MODULE 6: 作图法与实验简述 (11 题)
    # ==========================================================================
    {
        "module": "作图法与实验简述", "qtype": "填空题", "source": "习题课母题", "number": "一、11",
        "text": "校正曲线中相邻实验点之间用（        ）连接，因此校正曲线是（        ）图。",
        "options": [], "auto_key": [],
        "answer": "直线（直线段）；折线\n解析：高频必考！23-24 期末单选 3、24-25 期末填空 7 与单选 6 均考查校正曲线。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "填空题", "source": "习题课母题", "number": "一、22",
        "text": "作图时，在横纵坐标上应标出（        ）、（        ）和（        ）。",
        "options": [], "auto_key": [],
        "answer": "物理量名称（或代号）；单位；标度（分刻度）\n解析：再加上图名、规范描点（用 `×`）、规范连线，即为作图 6 要素！",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "选择题", "source": "习题课母题", "number": "二、4",
        "text": "对于作图法，下列说法正确的是（ ）。",
        "options": [
            {"label": "A", "text": "作图时不宜选用三、六、七等小格对应可靠数字的最后一位。"},
            {"label": "B", "text": "作图时纵坐标和横坐标的比例一定要相同。"},
            {"label": "C", "text": "坐标原点要与变量的零点一致。"},
            {"label": "D", "text": "连线的时候一定要使所有的数据点都落在曲线上。"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：标度只选 1、2、5 及其 $10^n$ 倍，不选 3、6、7（A 对）；纵横比例可不同（B 错）；原点不必为 $(0,0)$（C 错）；平滑曲线不必过每一点（D 错）。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "简答题", "source": "习题课母题", "number": "三、3 (5分)",
        "text": "列举本学期做过的四个实验，简述任意一次实验的实验方法和学习心得。（5 分）",
        "options": [], "auto_key": [],
        "answer": "按以下结构组织，稳拿满分：\n1. **列举四个本学期实验**（按你实际做过的填写，如：长度与固体密度测量、拉伸法测金属丝杨氏模量、刚体转动惯量测量、示波器的使用/惠斯通电桥/声速测量等）；\n2. **简述任意一次实验方法**：说清实验目的、主要仪器、核心测量技巧（如光杠杆微小伸长放大法、逐差法、累积测多周期减小误差等）；\n3. **学习心得/特色**：结合误差控制、数据处理方法（逐差/作图/不确定度评定）谈收获。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.4 实验简述题万能答题素材"
    },
    {
        "module": "作图法与实验简述", "qtype": "选择题", "source": "23-24期末A卷", "number": "二、3",
        "text": "作图时，相邻的实验测量点用直线连接起来，称为校正曲线，该曲线图是（ ）。",
        "options": [
            {"label": "A", "text": "拟合直线图"},
            {"label": "B", "text": "曲线图"},
            {"label": "C", "text": "折线图"},
            {"label": "D", "text": "定标曲线"}
        ],
        "auto_key": ["C"],
        "answer": "C\n解析：校正曲线用直线段依次连接相邻数据点，属于折线图。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "简答题", "source": "23-24期末A卷", "number": "三、3 (5分)",
        "text": "简述题：本学期你一共做过四次实验，请把这四次实验的实验名称列举出来，简述任意一次实验所使用的实验方法及特色。（5 分）",
        "options": [], "auto_key": [],
        "answer": "作答模板：\n1. 如实列举 4 个实验名称（占 2 分）；\n2. 任选 1 个最熟悉的实验（如拉伸法测杨氏模量 / 扭摆测转动惯量 / 声速测量 / 示波器使用），按“测量原理 → 特色方法（如光杠杆放大、逐差法消除误差等）→ 实验误差控制”写 4–6 句话（占 3 分）。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.4 实验简述题万能答题素材"
    },
    {
        "module": "作图法与实验简述", "qtype": "填空题", "source": "24-25期末A卷", "number": "一、7",
        "text": "作图法处理数据时，（        ）曲线不一定要过每一个数据点，但（        ）曲线是必须用直线段连接相邻的实验点。",
        "options": [], "auto_key": [],
        "answer": "平滑（拟合）；校正\n解析：平滑/拟合曲线反映总体规律，不必过每点；校正曲线必须逐点直线相连成折线。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、6",
        "text": "在做校正曲线时，纵坐标对应的物理量是（ ）。",
        "options": [
            {"label": "A", "text": "修正值"},
            {"label": "B", "text": "标准值"},
            {"label": "C", "text": "被校值"},
            {"label": "D", "text": "绝对误差"}
        ],
        "auto_key": ["A"],
        "answer": "A\n解析：校正曲线（如电表校准曲线）横坐标为被校表读数，纵坐标为**修正值** $\\Delta I = I_{\\text{标}} - I_{\\text{被}}$！",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "选择题", "source": "24-25期末A卷", "number": "二、7",
        "text": "用作图法处理数据时，下列做法正确的是（ ）。",
        "options": [
            {"label": "A", "text": "当画平滑曲线时，必须使曲线通过每个数据点。"},
            {"label": "B", "text": "在一个坐标系中画多条曲线时，用不同的描点标记进行区分。"},
            {"label": "C", "text": "坐标原点必须是 $(0,0)$，否则曲线会失真。"},
            {"label": "D", "text": "为了使作图精度与数据精度保持一致，取图纸最小格为数据有效数字的末位。"}
        ],
        "auto_key": ["B"],
        "answer": "B\n解析：A 错（平滑曲线不必过每点）；C 错（原点不必是 $(0,0)$）；**D 极易错！** 最小格应对应**可靠数字的最后一位**（即有效数字的倒数第二位），而可疑位（有效数字末位）在小格之间估计！因此选 **B**！",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "简答题", "source": "24-25期末A卷", "number": "三、1 (8分)",
        "text": (
            "某温差电偶的电动势 $E$ 随温度 $t$ 的变化数据如下表所示，用作图法按作图规则作出 $E-t$ 关系图，要求作图要素齐备。（8 分）\n\n"
            "| 次数 | 1 | 2 | 3 | 4 | 5 | 6 |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |\n"
            "| $t\\;( {}^\\circ\\text{C})$ | 40.0 | 50.0 | 60.0 | 70.0 | 80.0 | 90.0 |\n"
            "| $E\\;(\\text{mV})$ | 1.01 | 1.38 | 1.75 | 2.11 | 2.48 | 2.84 |\n\n"
            "（请在草稿纸或坐标纸上规范画出，也可拍照上传提交给 Agent 逐项按阅卷标准批阅！）"
        ),
        "options": [], "auto_key": [],
        "answer": (
            "### 24-25 作图题 8 分自查核对清单（每缺 1 项扣 1 分！）\n"
            "1. **图名**：上方居中写 `温差电偶电动势 E 随温度 t 的变化关系图`；\n"
            "2. **横纵坐标物理量 + 单位**：横轴 `t (°C)`，纵轴 `E (mV)`；\n"
            "3. **合理起点与分度**：横轴起点选 `30` 或 `40`（到 `90` 或 `100`，每大格 `10°C`、每小格 `1°C` 或 `2°C`）；纵轴起点选 `1.0`（到 `3.0`，每大格 `0.5 mV` 或 `0.4 mV`，最小格对应 `0.05` 或 `0.1 mV`），让图线铺满图幅；\n"
            "4. **规范描点**：全部 6 个点用 **`×`** 标记（绝不用圆点 `.`）；\n"
            "5. **规范连线**：用直尺画一条**平滑直线**，使各点尽量落在直线上或均匀分布在直线两侧。"
        ),
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.3 作图法 6 要素与防扣分清单"
    },
    {
        "module": "作图法与实验简述", "qtype": "简答题", "source": "24-25期末A卷", "number": "三、4 (4分)",
        "text": "(1) 简述本课程中数据处理常用的方法有哪些。(2) 结合本学期做过的实验，举一例实验说明，用了什么数据处理方法。（4 分）",
        "options": [], "auto_key": [],
        "answer": "参考满分要点：\n1. **常用数据处理方法**（2 分）：列表法、作图法、逐差法、最小二乘法（线性回归法）、平均值法与不确定度评定法；\n2. **结合实验举例**（2 分）：例如在《拉伸法测金属丝杨氏模量》实验中，砝码等间隔增减，采用**逐差法**求标尺平均变化量 $\\overline{\\Delta n}$，充分利用所有数据并减小偶然误差；或《电表改装与校准》采用**作图法**绘制校正折线图；或《单摆测重力加速度》采用平均值法与不确定度传递公式计算 $g$。",
        "note_file": "03-最小二乘法与作图规范红线.md", "note_section": "3.4 实验简述题万能答题素材"
    },
]

# Merge exact duplicate questions between Exercise Class and 23-24 Exam
# Maps duplicate (source, number) -> canonical (source, number)
DUPLICATE_TO_CANONICAL = {
    ("23-24期末A卷", "一、2"): ("习题课母题", "一、2"),
    ("23-24期末A卷", "一、8"): ("习题课母题", "一、16"),
    ("23-24期末A卷", "二、9"): ("习题课母题", "二、10"),
    ("23-24期末A卷", "一、3"): ("习题课母题", "一、13"),
    ("23-24期末A卷", "一、4"): ("习题课母题", "一、14"),
    ("23-24期末A卷", "一、9"): ("习题课母题", "一、17"),
    ("23-24期末A卷", "二、5"): ("习题课母题", "二、1"),
    ("23-24期末A卷", "二、8"): ("习题课母题", "二、13"),
    ("23-24期末A卷", "二、10"): ("习题课母题", "二、11"),
    ("23-24期末A卷", "二、6"): ("习题课母题", "二、12"),
    ("23-24期末A卷", "三、3 (5分)"): ("习题课母题", "三、3 (5分)"),
}

# Pre-index canonical entries for source/number merging
merged_meta = {}
for dup_key, canon_key in DUPLICATE_TO_CANONICAL.items():
    merged_meta.setdefault(canon_key, []).append(dup_key)

# Assign stable IDs and module indices after deduplication
mod_counters = {}
final_questions = []
for q in raw_questions:
    key = (q["source"], q["number"])
    if key in DUPLICATE_TO_CANONICAL:
        continue
    m = q["module"]
    mod_counters[m] = mod_counters.get(m, 0) + 1
    idx = mod_counters[m]

    sources = [q["source"]]
    numbers = [q["number"]]
    source_label = q["source"]
    number_label = q["number"]
    if key in merged_meta:
        for ds, dn in merged_meta[key]:
            if ds not in sources:
                sources.append(ds)
            numbers.append(dn)
        source_label = " · ".join(sources)
        short_tags = [f"{s.replace('期末A卷','').replace('母题','')}{n}" for s, n in [key] + merged_meta[key]]
        number_label = " / ".join(short_tags)

    item = {
        "id": f"{m}_{idx}",
        "module": m,
        "q_idx": idx,
        "qtype": q["qtype"],
        "source": source_label,
        "sources": sources,
        "number": number_label,
        "raw_numbers": numbers,
        "text": q["text"],
        "options": q["options"],
        "q_figs": q.get("q_figs", []),
        "answer": q["answer"],
        "a_figs": q.get("a_figs", []),
        "auto_key": q["auto_key"],
        "note_file": q["note_file"],
        "note_section": q["note_section"],
    }
    final_questions.append(item)

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(final_questions, f, ensure_ascii=False, indent=2)

print(f"\nWrote {len(final_questions)} deduplicated questions to {OUT_PATH} (merged {len(DUPLICATE_TO_CANONICAL)} duplicates)")
for m, c in mod_counters.items():
    print(f"  - {m}: {c}")
