# 🔴🟡 Connect Four AI Game | توثيق مشروع الذكاء الاصطناعي (Adversarial Search)

[![Algorithm](https://img.shields.io/badge/AI%20Algorithm-Depth--Limited%20Minimax%20%2B%20Alpha--Beta-1f56c7)](#)
[![Optimization](https://img.shields.io/badge/Move%20Ordering-13.1x%20Faster%20Pruning-e63946)](#)
[![Interfaces](https://img.shields.io/badge/Dual%20UI-Tkinter%20GUI%20%26%20CLI-0f766e)](#)
[![Architecture](https://img.shields.io/badge/Architecture-Clean%20Game%20Contract%20%7C%20Immutable%20State-1d4ed8)](#)
[![Python](https://img.shields.io/badge/Python-3.x%20(Zero%20External%20Dependencies)-3776AB?logo=python&logoColor=white)](#)
[![Course](https://img.shields.io/badge/Course-Artificial%20Intelligence%20(BFCAI)-orange)](#)

> **AR:** مشروع **Connect Four AI** هو نظام ذكاء اصطناعي متكامل يحاكي اللعبة الاستراتيجية الشهيرة **(الأربعة المتتالية / كونكت 4)** على رقعة قياسية بحجم $6 \times 7$ ($42$ خانة، $69$ نافذة فوز محتملة، وفضاء حالات يقارب $4.5 \times 10^{12}$ موضعاً)، مبني على خوارزميات **البحث التنافسي (`Adversarial Search`)**. يعتمد الوكيل الذكي (`AI Agent`) على خوارزمية **`Depth-Limited Minimax`** المدعومة بتقنية **التقليم ألفا-بيتا (`Alpha-Beta Pruning`)** وترتيب الحركات (**`Winning-Move + Center-First Move Ordering`**) لتسريع البحث بمقدار **$13.1\times$** عند العمق $5$ وتقليص العقد المفحوصة بنسبة **$93.8\%$** مع الحفاظ على نفس القرار الأمثل، وتقييم نهائي يفضّل الفوز الأسرع والخسارة الأبطأ (`WIN_SCORE + depth`)، بالإضافة إلى **دالة تقييم استدلالية موضعية (`Window-Based Heuristic Evaluation`)** تفحص العمود الأوسط وجميع النوافذ الـ $69$. صُمم المشروع وفق معمارية نظيفة (`Clean Modular Architecture`) تفصل تماماً بين منطق اللعبة ومحرك الذكاء الاصطناعي عبر واجهة مجردة (`Abstract Game Interface`) وحالة غير قابلة للتعديل (`Immutable State`)، ويدعم $3$ أنماط لعب (`Human vs Human`، `Human vs AI`، و `AI vs AI`)، و $3$ مستويات صعوبة (`Easy`, `Medium`, `Hard`)، مع واجهتين للتفاعل: **واجهة رسومية احترافية (`Tkinter GUI`)** بتصميم مستوحى من ألعاب الموبايل مع حركة سقوط بالجاذبية، و**واجهة طرفية نصية (`Terminal CLI`)**.  
> **EN:** **Connect Four AI** is a complete **Adversarial Search** game-playing system on a standard $6 \times 7$ board ($42$ cells, $69$ winning windows, ~4.5 trillion reachable states) powered by **Depth-Limited Minimax**, **Alpha-Beta Pruning**, **Two-Stage Move Ordering** (immediate winning moves first, then center-first `COLUMN_ORDER`, yielding a **$13.1\times$** speedup and **$93.8\%$** node reduction at depth 5), faster-win / slower-loss terminal scoring (`WIN_SCORE + depth`), and a **Window-Based Heuristic Evaluation Function**. Built around a strict **Abstract `Game` Contract** and **Immutable `State`**, it supports three game modes (`Human vs Human`, `Human vs AI`, `AI vs AI`), three calibrated difficulty tiers (`Easy`, `Medium`, `Hard`), and dual interchangeable frontends (**Mobile-Styled `Tkinter` GUI** & **Interactive `CLI`**) using pure Python with zero external dependencies.

🎓 **Academic Supervision (الإشراف الأكاديمي):**
- **Course Instructor (الدكتورة الخاصة بالمادة):** **Dr. Esraa Abdelhamid (د. إسراء عبد الحميد)**
- **Teaching Assistant (المعيدة الخاصة بمادة الـ AI):** **Eng. Menna Youssif (م. منة يوسف)**
- **Institution (الكلية):** كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (`Faculty of Computers and Artificial Intelligence — Benha University, BFCAI`) • *الفرقة الثالثة — قسم الذكاء الاصطناعي (`Third Year • Artificial Intelligence Department`)*

📌 **Current Deliverable Milestone (مخرجات المشروع المكتملة — Team #3):**
- ✅ **بيئة وقواعد اللعبة (`Game Engine`):** بناء الواجهة المجردة `Game`، تمثيل الحالة غير القابلة للتعديل `Immutable State`، وتطبيق قواعد `ConnectFour` كاملةً شاملةً الجاذبية، فحص الفوز في الاتجاهات الأربعة (`69` نافذة)، تمييز جميع خانات خط الفوز (`winning_cells`)، وحالات التعادل.
- ✅ **محرك الذكاء الاصطناعي (`Adversarial AI Engine`):** تطبيق `Depth-Limited Minimax` مع `Alpha-Beta Pruning` وترتيب الحركات (الفوز الفوري أولاً ثم المنتصف أولاً `COLUMN_ORDER`)، وتقييم نهائي يفضّل الفوز الأسرع، ودالة تقييم استدلالية موضعية `evaluate()`، وثلاثة مستويات صعوبة (`Easy`, `Medium`, `Hard`).
- ✅ **واجهات المستخدم وأنماط اللعب (`Dual UI & Game Loop`):** واجهة رسومية تفاعلية `Tkinter GUI` بالرقعة الزرقاء الكلاسيكية والأقراص الحمراء والصفراء مع مؤثرات بصرية (`Ghost Hover Preview`، `Gravity Drop Animation`، حلقة الفوز الخضراء، وعرض إحصائيات `Nodes` و `Time`)، بجانب واجهة `CLI` نصية مع التحقق الكامل من المدخلات (`Input Validation`).
- ✅ **الاختبارات وقياس الأداء (`Verification & Benchmarking`):** حزمة اختبارات آلية للقواعد (`16` اختبار وحدات شاملةً `200` مباراة عشوائية كاملة)، وإثبات صحة التقليم والمنطق على `NimGame` و `ConnectFour` (`12` اختباراً)، وأداة قياس سرعة وقوة المستويات (`benchmark.py`).

🔗 **Quick Project Links (روابط المشروع السريعة):**
- 💻 **GitHub Repository (مستودع المشروع الرسمي):** [Connect-Four-AI](https://github.com/Mohamed-Tamer-Ai/Connect-Four-AI)
- 📜 **Architecture Contract (عقد المعمارية وتسمية الوحدات):** [CONTRACT.md](./CONTRACT.md)
- 🚀 **Main Entry Point (نقطة تشغيل النظام):** [main.py](./main.py)
- 📄 **Project Summary PDF (ملخص المشروع):** [Connect Four.pdf](./docs/Connect%20Four.pdf)
- 📘 **Line-by-Line Arabic Code Guide (شرح الكود سطر سطر):** [شرح_Connect_Four_سطر_سطر.pdf](./docs/شرح_Connect_Four_سطر_سطر.pdf)

---

## 📑 Table of Contents (فهرس المحتويات)
1. [نظرة عامة، توصيف المشكلة، وأهداف المشروع (Project Overview, Problem Statement & Objectives)](#-1-نظرة-عامة-توصيف-المشكلة-وأهداف-المشروع-project-overview-problem-statement--objectives)
2. [توصيف بيئة اللعب وتمثيل الفضاء البحثي (Game Environment, PEAS & State Space Formulation)](#-2-توصيف-بيئة-اللعب-وتمثيل-الفضاء-البحثي-game-environment-peas--state-space-formulation)
3. [البنية المعمارية للنظام وهندسة البرمجيات (System Architecture, Clean Contract & Tech Stack)](#-3-البنية-المعمارية-للنظام-وهندسة-البرمجيات-system-architecture-clean-contract--tech-stack)
4. [خوارزميات الذكاء الاصطناعي والبحث التنافسي (Adversarial Search: Minimax, Alpha-Beta & Heuristics)](#-4-خوارزميات-الذكاء-الاصطناعي-والبحث-التنافسي-adversarial-search-minimax-alpha-beta--heuristics)
5. [أنماط اللعب وواجهات المستخدم المزدوجة (Play Modes & Dual UI: Tkinter GUI & CLI)](#-5-أنماط-اللعب-وواجهات-المستخدم-المزدوجة-play-modes--dual-ui-tkinter-gui--cli)
6. [الاختبارات القياسية وتقييم أداء الذكاء الاصطناعي (Verification Suite & AI Performance Benchmarks)](#-6-الاختبارات-القياسية-وتقييم-أداء-الذكاء-الاصطناعي-verification-suite--ai-performance-benchmarks)
7. [هيكل المستودع وتوصيف الملفات (Repository Structure & Modules Breakdown)](#-7-هيكل-المستودع-وتوصيف-الملفات-repository-structure--modules-breakdown)
8. [دليل التشغيل السريع والأوامر (Installation, Quick-Start & Execution Guide)](#-8-دليل-التشغيل-السريع-والأوامر-installation-quick-start--execution-guide)
9. [فريق العمل والإشراف الأكاديمي (Project Team — Team #3 & Academic Supervision)](#-9-فريق-العمل-والإشراف-الأكاديمي-project-team--team-3--academic-supervision)

---

## 📌 1. نظرة عامة، توصيف المشكلة، وأهداف المشروع (Project Overview, Problem Statement & Objectives)

```math
\text{Immutable State} \rightarrow \text{Legal Columns + Move Ordering} \rightarrow \text{Depth-Limited Minimax }(\alpha\text{-}\beta) \rightarrow \text{Window Heuristic} \rightarrow \text{Optimal Column}
```

### 1.1 توصيف المشكلة البحثية في الذكاء الاصطناعي (Problem Statement)
*تُمثل لعبة **Connect Four** مسألة كلاسيكية في البحث التنافسي (`Adversarial Search`) ونظرية الألعاب (`Game Theory`)؛ إذ رغم بساطة قواعدها فإن اتساع فضاء حالاتها وطبيعة التهديدات المتقاطعة تجعل البحث الشامل غير عملي في الوقت الحقيقي:*

| # | التحدي الهندسي والبحثي (Key Challenge) | المفهوم في الذكاء الاصطناعي (AI Concept) | التحليل التفصيلي بالعربية |
| :-: | :--- | :--- | :--- |
| **1** | **ضخامة شجرة البحث**<br/>*(State-Space Explosion)* | `State Space` ($\approx 4.5 \times 10^{12}$), `Branching Factor = 7` | تحتوي رقعة $6 \times 7$ على ما يقارب **$4.5$ تريليون** موضع قانوني وبعمق أقصى $42$ نقلة، ما يجعل البحث الكامل (`Full-Depth Search`) مستحيلاً في الوقت الحقيقي دون تحديد عمق البحث وتقليم الفروع. |
| **2** | **الجاذبية وكشف الفوز متعدد الاتجاهات**<br/>*(Gravity & Multi-Directional Threats)* | `69 Winning Windows` across 4 Axes | كل قرص يسقط لأدنى صف فارغ في العمود المختار، ويجب رصد الفوز أو التهديدات أفقياً ورأسياً وقطرياً (قطران) عبر $69$ نافذة رباعية بدقة وسرعة عالية. |
| **3** | **تأثير الأفق عند تحديد العمق**<br/>*(Horizon Effect at Depth Limit)* | `Heuristic State Evaluation` | عند إيقاف البحث عند عمق محدد (`Depth Limit`)، قد لا يرى الوكيل خطة الفوز النهائية؛ لذا يحتاج إلى دالة تقييم موضعية توازن بين السيطرة على المنتصف، بناء الخطوط، وصدّ تهديدات الخصم الفورية. |
| **4** | **زمن الاستجابة في اللعب التفاعلي**<br/>*(Real-Time Decision Latency)* | `Alpha-Beta Pruning` & `Center-First Ordering` | يحتاج المستخدم البشري إلى استجابة فورية وسلسة من الـ `AI` (أقل من نصف ثانية حتى في مستوى `Hard`)؛ والبحث بدون تقليم وترتيب ذكي للأعمدة يهدر الوقت في فروع هامشية غير مؤثرة. |
| **5** | **الاعتمادية وفصل الطبقات البرمجية**<br/>*(Tight Coupling Risk)* | `Clean Architecture` & `Interface Segregation` | خلط كود خوارزمية `Minimax` بتفاصيل المصفوفات الداخلية أو واجهة الرسم يصعّب الاختبار والعمل الجماعي؛ لذا تُفصل الطبقات عبر عقد برمجي صارم (`Game Contract`). |

### 1.2 أهداف المشروع (Project Objectives)
- **الهدف العام (`General Objective`):** تصميم وتطوير لعبة **Connect Four** تفاعلية مدعومة بوكيل ذكاء اصطناعي تنافسي (`Adversarial AI Agent`) قادر على التخطيط المسبق، صدّ التهديدات، وتفضيل الفوز الأسرع بكفاءة زمنية عالية، مع توفير تجربة استخدام مزدوجة (`GUI & CLI`) وبنية برمجية معيارية قابلة للاختبار والتوسع.

| # | الهدف التفصيلي (Specific Objective) | التوصيف التقني (Technical Specification) | التوصيف الهندسي بالعربية |
| :-: | :--- | :--- | :--- |
| **1** | **🧠 بناء محرك قرار تنافسي دقيق**<br/>*(Adversarial Decision Engine)* | `Depth-Limited Minimax` with `WIN_SCORE + depth` & dynamic `game.player(state)` | تطوير خوارزمية `Minimax` محددة العمق تعتمد على استعلام `game.player(state)` في كل عقدة وتُفضّل الفوز الأسرع والخسارة الأبطأ. |
| **2** | **⚡ تسريع البحث دون فقدان الدقة**<br/>*(Lossless Search Optimization)* | `Alpha-Beta Pruning` + `Winning-First & Center-First Ordering` ($13.1\times$ faster) | دمج التقليم `Alpha-Beta` مع ترتيب الأعمدة الواعدة والوسطى أولاً لتقليص العقد المفحوصة بنسبة $93.8\%$ عند العمق $5$ مع تطابق القرار الأمثل $100\%$. |
| **3** | **🎯 تصميم دالة تقييم استدلالية موضعية**<br/>*(Window-Based Heuristic)* | Center column ($\pm 3$) + `69` windows (`+50`, `+10`, `-80`, `-10`) | صياغة دالة `evaluate()` تقيم السيطرة على المنتصف وتُعطي أولوية أعلى لصدّ تهديد الخصم الثلاثي (`-80`) مقارنةً ببناء التهديد (`+50`). |
| **4** | **🎚️ تدرج مستويات الصعوبة**<br/>*(Adaptive Difficulty Scaling)* | `Easy` (`depth=2, 30% random`), `Medium` (`depth=4`), `Hard` (`depth=6`) | توفير $3$ مستويات صعوبة متوازنة عبر التحكم في عمق البحث ونسبة العشوائية لتناسب جميع مستويات اللاعبين بسرعة استجابة ممتازة. |
| **5** | **🎨 توفير واجهة رسومية ونصية متكاملة**<br/>*(Dual Interactive Frontends)* | `Tkinter Mobile-Style GUI` & `CLI` sharing identical UI protocol | بناء واجهة رسومية كلاسيكية (`GUI`) وواجهة طرفية (`CLI`) تتشاركان نفس البروتوكول البرمجي (`show_state`, `get_move`, `show_message`, `show_winner`). |
| **6** | **🧪 التحقق الصارم وقياس الأداء**<br/>*(Automated Testing & Benchmarking)* | `16` Rule Tests (`200` Random Games), `12` Minimax/Nim Tests, & Benchmark | التحقق الآلي من سلامة القواعد وعدم قابلية الحالة للتعديل، ومطابقة قرارات `Alpha-Beta` مع `Minimax` الصريح، وقياس سرعة وقوة كل مستوى. |

---

## 🌐 2. توصيف بيئة اللعب وتمثيل الفضاء البحثي (Game Environment, PEAS & State Space Formulation)

### 2.1 خصائص بيئة الوكيل الذكي (PEAS & Environment Properties)
تُصنف بيئة لعبة **Connect Four** وفق معايير الذكاء الاصطناعي الأكاديمية (مرجع *Russell & Norvig — Artificial Intelligence: A Modern Approach*) كالتالي:

| الخاصية البيئية (Property) | التصنيف في المشروع (Classification) | التفسير العلمي في سياق اللعبة |
| :--- | :--- | :--- |
| **Observability (قابلية الملاحظة)** | **`Fully Observable`** *(مرئية بالكامل)* | يرى الوكيل الذكي جميع خانات الرقعة ($6 \times 7$)، آخر حركة، وصاحب الدور في كل لحظة دون أي معلومات مخفية. |
| **Determinism (الحتمية)** | **`Deterministic`** *(حتمية)* | إسقاط قرص في عمود قانوني `action` يؤدي دائماً وبشكل حتمي إلى حالة تالية واحدة `result(state, action)` بحكم الجاذبية دون أي عنصر عشوائي في البيئة. |
| **Agents & Payoff (تعدد الوكلاء والعائد)** | **`Multi-Agent, Competitive, Zero-Sum`** *(تنافسية صفرية المجموع)* | لاعبان متنافسان ($p_1, p_2$)؛ فوز أحدهما ($+1$) يقابله خسارة الآخر ($-1$)، والتعادل ($0$) للطرفين: $\text{Utility}(s, 1) = -\text{Utility}(s, 2)$. |
| **Dynamics & State Space (طبيعة الفضاء)** | **`Static, Discrete, Sequential, Finite`** *(ثابتة، متقطعة، ومحدودة)* | لا تتغير الرقعة أثناء تفكير الوكيل، وتنتهي كل مباراة حتماً خلال $42$ نقلة كحد أقصى عبر فضاء حالات يقارب $4.5 \times 10^{12}$ موضعاً. |

### 2.2 الصياغة الرياضية لمسألة البحث (Formal Search Problem Formulation)

```text
         1   2   3   4   5   6   7    (Human Columns: col + 1)
         0   1   2   3   4   5   6    (Internal Action Index: col)
Row 5  | . | . | . | . | . | . | . |  ← Top Row (legal if empty)
Row 4  | . | . | . | . | . | . | . |
Row 3  | . | . | . | X | . | . | . |  ← Win Directions:
Row 2  | . | . | X | O | . | . | . |     → Horizontal (0, 1)   ↑ Vertical (1, 0)
Row 1  | . | X | O | O | . | . | . |     ↗ Up-Right   (1, 1)   ↖ Up-Left  (1, -1)
Row 0  | X | O | X | O | . | . | . |  ← Bottom Row (gravity drops discs here first)
       +---------------------------+
         Total: 6×7 = 42 cells | 69 winning 4-cell windows (24 H + 21 V + 24 D)
```

| مكون صياغة المسألة (Component) | التمثيل البرمجي في الكود (`Code Representation`) | الشرح التفصيلي بالعربية |
| :--- | :--- | :--- |
| **1. الحالة الابتدائية (`Initial State`)** | `game.initial_state()` $\rightarrow$ `State` فارغ (`player=1`, `moves_played=0`) | رقعة $6 \times 7$ خالية تماماً (`EMPTY = 0`)، لا يوجد فائز (`winner=0`)، ويبدأ اللاعب رقم `1`. |
| **2. تمثيل الحالة (`Immutable State`)** | `@dataclass(frozen=True) class State` في `game/state.py` | كائن غير قابل للتعديل (`Immutable`) يحتوي على: `board` (مصفوفة `tuples` بحجم $6 \times 7$ حيث `board[0]` الصف السفلي)، `player`، `last_move`، `winner`، `winning_cells`، و `moves_played`. |
| **3. دالة اللاعب الحالي (`Player Function`)** | `game.player(state)` $\rightarrow$ `1` أو `2` | تُرجع رقم اللاعب صاحب الدور الحالي دون افتراض التناوب الثابت داخل محرك البحث. |
| **4. الأفعال القانونية (`Legal Actions`)** | `game.actions(state)` $\rightarrow$ `list[int]` | قائمة بالأعمدة التي يكون صفها العلوي (`ROWS - 1`) فارغاً، مرتبةً من المنتصف إلى الأطراف وفق `COLUMN_ORDER = (3, 2, 4, 1, 5, 0, 6)`. |
| **5. نموذج الانتقال (`Transition Model`)** | `game.result(state, action)` $\rightarrow$ `New State` | يتحقق من قانونية العمود، يجد أدنى صف فارغ (`_drop_row`)، ينشئ لوحة جديدة (`_set`)، يفحص الخطوط المارة بآخر قرص فقط (`_find_win`) لتحديد `winner` و `winning_cells`، ويزيد `moves_played`. |
| **6. اختبار النهاية (`Terminal Test`)** | `game.is_terminal(state)` $\rightarrow$ `bool` | تنتهي اللعبة عند وجود فائز (`winner != EMPTY`) أو امتلاء الرقعة (`moves_played == 42`). |
| **7. دالة المنفعة (`Utility Function`)** | `game.utility(state, player)` $\rightarrow$ `int` $\in \{-1, 0, +1\}$ | تُرجع `+1` إذا فاز اللاعب `player`، و `-1` إذا خسر، و `0` في حالة التعادل أو عدم انتهاء المباراة. |

---

## 🏗️ 3. البنية المعمارية للنظام وهندسة البرمجيات (System Architecture, Clean Contract & Tech Stack)

يعتمد المشروع على نفس المعمارية المعيارية الصارمة (**`Contract-Driven Modular Architecture`**) الموثقة في [`CONTRACT.md`](./CONTRACT.md)، والتي تفصل تماماً بين قواعد اللعبة (`Game Rules`)، الذكاء الاصطناعي (`AI Search`)، التحكم في سير المباراة (`Controller`)، وواجهات التفاعل (`CLI / GUI`):

```mermaid
flowchart LR
    subgraph Entry["1. Entry Point"]
        MAIN["main.py<br/>UI, Mode & Difficulty Menus"]
    end

    subgraph UI["2. Dual User Interfaces (ui/)"]
        GUI["ui/gui.py<br/>Tkinter Mobile-Style Window<br/>(Classic Blue Board & Gravity Drop)"]
        CLI["ui/cli.py<br/>Interactive Terminal CLI<br/>(Column Parser & Validation)"]
    end

    subgraph CoreLoop["3. Game Controller & Players"]
        LOOP["controller/game_loop.py<br/>play_game(), describe_move() & GameRestart"]
        BASE["players/base_player.py<br/>Abstract BasePlayer"]
        HUMAN["players/human_player.py<br/>HumanPlayer (via ui.get_move)"]
        AI_P["players/ai_player.py<br/>AIPlayer (Difficulty + Stats)"]
    end

    subgraph AIEngine["4. Adversarial AI Engine (ai/)"]
        MM["ai/minimax.py<br/>Depth-Limited Minimax<br/>Alpha-Beta & Move Ordering"]
        EVAL["ai/evaluation.py<br/>Window Heuristic Evaluation<br/>(Center + 69 Windows)"]
        DIFF["ai/difficulty.py<br/>DIFFICULTY_LEVELS<br/>(Easy / Medium / Hard)"]
    end

    subgraph Domain["5. Game Domain & Contract (game/)"]
        ABC["game/game_interface.py<br/>Abstract Game (6 Methods)"]
        C4["game/connect_four.py<br/>ConnectFour Rules Engine"]
        STATE["game/state.py & constants.py<br/>Frozen Immutable State & WINDOWS"]
    end

    MAIN --> GUI
    MAIN --> CLI
    MAIN --> LOOP
    LOOP --> GUI
    LOOP --> CLI
    BASE --> HUMAN
    BASE --> AI_P
    LOOP --> HUMAN
    LOOP --> AI_P
    HUMAN -->|"get_move()"| GUI
    HUMAN -->|"get_move()"| CLI
    AI_P --> DIFF
    AI_P --> MM
    MM --> EVAL
    LOOP -->|"Only 6 Contract Methods"| ABC
    MM -->|"Only 6 Contract Methods"| ABC
    EVAL -->|"Game Contract + Read-Only Board"| STATE
    C4 -.->|"Implements"| ABC
    C4 --> STATE
```

### 💻 القواعد المعمارية الذهبية والتقنيات المستخدمة (Golden Architectural Rules & Stack)

| الطبقة البرمجية (Layer) | الوحدات والتقنيات (`Modules & Tech`) | القاعدة الهندسية في المشروع (Architectural Principle) |
| :--- | :--- | :--- |
| **1. عقد اللعبة المجرد**<br/>*(Game Interface Contract)* | `abc.ABC`, `Game` (`6 abstract methods`) | يتواصل محرك البحث (`ai/minimax.py`) وحلقة اللعب (`controller/game_loop.py`) مع اللعبة **حصرياً** عبر الدوال الست: `initial_state`, `player`, `actions`, `result`, `is_terminal`, `utility`. |
| **2. استثناء التقييم الموضعي**<br/>*(Read-Only Heuristic Exception)* | `ai/evaluation.py` | هذا هو الملف الوحيد داخل `ai/` المسموح له بقراءة `state.board` **للقراءة فقط**؛ لأن التقييم الموضعي يحتاج فحص توزيع الأقراص داخل العمود الأوسط والنوافذ الـ $69$. |
| **3. ثبات الحالة**<br/>*(State Immutability)* | `@dataclass(frozen=True)`, Nested `tuple`s | الكائن `State` غير قابل للتعديل مطلقاً؛ دالة `result(state, action)` تُنشئ حالة جديدة كلياً مما يمنع أخطاء التعديل الجانبي (`Side-Effect Bugs`) أثناء التراجع في شجرة `Minimax`. |
| **4. استقلالية اللاعبين وتبديل الواجهات**<br/>*(Polymorphic Players & Pluggable UI)* | `BasePlayer`, `tkinter.Canvas`, `CLI` | تشترك `ui/gui.py` و `ui/cli.py` في نفس البروتوكول (`show_state`, `show_message`, `show_winner`, `get_move`) مع استيراد `tkinter` عند الطلب فقط (`Lazy Import`). |

---

## 🧠 4. خوارزميات الذكاء الاصطناعي والبحث التنافسي (Adversarial Search: Minimax, Alpha-Beta & Heuristics)

### 4.1 خوارزمية `Depth-Limited Minimax` مع تفضيل الفوز الأسرع (`Faster-Win / Slower-Loss Scoring`)
في [`ai/minimax.py`](./ai/minimax.py)، يُحدد نوع العقدة في كل مستوى عبر الاستعلام الديناميكي `game.player(state) == my_player` (دون افتراض تناوب منطقي ثابت)، وتستخدم الحالات النهائية الصيغة:

```math
\text{terminal\_value}(s, d, p_{\text{AI}}) = \text{Utility}(s, p_{\text{AI}}) \times (\text{WIN\_SCORE} + d), \qquad \text{WIN\_SCORE} = 1{,}000{,}000
```

بما أن `d` هو **العمق المتبقي**، فإن الفوز الأقرب (بعمق متبقٍ أكبر) يحصل على درجة أعلى، والخسارة الأبعد (بعمق متبقٍ أصغر) تكون أقل سوءاً؛ مما يجعل الوكيل يختار دائماً **أسرع فوز وأبطأ خسارة**:

```math
V(s, d) = \begin{cases}
\text{Utility}(s, p_{\text{AI}}) \times (10^{6} + d) & \text{if } \text{is\_terminal}(s) \\
\text{Evaluate}(s, p_{\text{AI}}) & \text{if } d = 0 \\
\max_{a \in \text{Actions}(s)} V(\text{Result}(s, a), d - 1) & \text{if } \text{Player}(s) = p_{\text{AI}} \;\;(\text{MAX Node}) \\
\min_{a \in \text{Actions}(s)} V(\text{Result}(s, a), d - 1) & \text{if } \text{Player}(s) \neq p_{\text{AI}} \;\;(\text{MIN Node})
\end{cases}
```

```mermaid
flowchart TD
    ROOT["MAX Node (AI Turn - Depth d)<br/>Order: Winning First, Then Center-First"]
    M1["Column 3 (Center / Winning)<br/>Tried 1st (Move Ordering)"]
    M2["Columns 2, 4, 1, 5, 0, 6<br/>Ordered Center to Edge"]
    M3["Pruned Branch<br/>Skipped when value >= beta"]

    WIN["Terminal Win Found!<br/>+(1,000,000 + depth)"]
    OPP_MIN["MIN Node (Opponent Turn - Depth d-1)<br/>game.player(state) != my_player"]
    LEAF["Depth = 0<br/>evaluate(game, state, my_player)"]

    ROOT -->|"1st Tried"| M1
    ROOT -->|"Next Tried"| M2
    ROOT -.->|"Alpha-Beta Cutoff"| M3
    M1 --> WIN
    M2 --> OPP_MIN
    OPP_MIN --> LEAF
```

### 4.2 التقليم ألفا-بيتا وترتيب الحركات ثنائي المرحلة (`Alpha-Beta Pruning & Two-Stage Move Ordering`)
لتقليص شجرة البحث ذات معامل التفرع $7$ إلى أقصى درجة ممكنة:
1. **معاملات التقليم (`Alpha & Beta Cutoffs`):**
   - **$\alpha$ (`Alpha`):** أفضل (أعلى) قيمة مضمونة للاعب `MAX` على المسار الحالي.
   - **$\beta$ (`Beta`):** أفضل (أقل) قيمة مضمونة للاعب `MIN` على المسار الحالي.
   - يتم قطع الفرع فوراً في عقدة `MAX` عندما `value >= beta`، وفي عقدة `MIN` عندما `value <= alpha`.
2. **ترتيب الحركات ثنائي المرحلة (`_ordered_children` / `order_actions`):**
   - **المرحلة 1 (الحركات الحاسمة):** تُرتّب الحركات حسب المنفعة الفورية `game.utility(child, my_player)` بحيث تُفحص حركات الفوز الفوري أولاً.
   - **المرحلة 2 (الأعمدة الوسطى أولاً):** لأن خوارزمية الفرز في بايثون مستقرة (`Stable Sort`)، تحتفظ باقي الحركات بترتيب `COLUMN_ORDER = (3, 2, 4, 1, 5, 0, 6)` الصادر من `game.actions()`.
   - والنتيجة الفعلية عند العمق `5`: تقليص العقد من **$19{,}608$** عقدة إلى **$1{,}212$** عقدة فقط (**$93.8\%$** أقل) وتسريع القرار بمقدار **$13.1\times$** مع تطابق القيمة المثلى تماماً!

### 4.3 دالة التقييم الاستدلالية الموضعية (`Window-Based Heuristic Evaluation`)
عند الوصول إلى حد العمق (`depth == 0`) في حالة غير نهائية، تحسب الدالة `evaluate(game, state, player)` في [`ai/evaluation.py`](./ai/evaluation.py) قيمة الموقف عبر العمود الأوسط وجميع النوافذ الـ $69$ (`WINDOWS`):

```math
\text{Evaluate}(s, p) = 3 \times \big(\text{Center}(p) - \text{Center}(3-p)\big) + \sum_{w \in \text{WINDOWS}} \text{score\_window}(w, p)
```

| نمط النافذة / الموضع (`Pattern`) | الثابت البرمجي (`Constant`) | الوزن (`Weight`) | التفسير الاستراتيجي بالعربية |
| :--- | :---: | :---: | :--- |
| قرص في العمود الأوسط (`col = 3`) | `CENTER_WEIGHT` | **`+3` / `-3`** | العمود الأوسط يدخل في أكبر عدد من خطوط الفوز الأفقية والقطرية الممكنة. |
| $3$ أقراص للاعب + خانة فارغة | `OWN_THREE` | **`+50`** | تهديد فوز مباشر لصالح الوكيل الذكي في النقلة القادمة. |
| $2$ قرصان للاعب + خانتان فارغتان | `OWN_TWO` | **`+10`** | خط مفتوح قابل للتطور نحو فوز مستقبلي. |
| $3$ أقراص للخصم + خانة فارغة | `OPPONENT_THREE` | **`-80`** | **تهديد خطير من الخصم**؛ وزنه أكبر من تهديدنا (`80 > 50`) لإعطاء الأولوية للدفاع والصدّ! |
| $2$ قرصان للخصم + خانتان فارغتان | `OPPONENT_TWO` | **`-10`** | تقليل فرص الخصم في بناء خطوط مستقبلية. |

> *ملاحظة أمان رياضية:* أقصى قيمة ممكنة لدالة التقييم (حوالي $6{,}000$) تبقى أقل بكثير من `WIN_SCORE = 1,000,000`، مما يضمن دائماً أن أي فوز حقيقي يتفوق على أي تقدير استدلالي.

### 4.4 مستويات صعوبة الذكاء الاصطناعي (`AI Difficulty Levels`)
تم ضبط ثلاثة مستويات متدرجة في [`ai/difficulty.py`](./ai/difficulty.py) و [`players/ai_player.py`](./players/ai_player.py):

| المستوى (`Level`) | عمق البحث (`Search Depth`) | نسبة العشوائية (`Random Chance`) | متوسط زمن الحركة (`Avg Time`) | السلوك الاستراتيجي للوكيل الذكي |
| :---: | :---: | :---: | :---: | :--- |
| **🟢 Easy**<br/>*(سهل)* | `depth = 2` | `30%` (`0.3`) | **`~1 ms`** (`0.001 s`) | يرى فوزه وتهديدات الخصم المباشرة لكنه يرتكب أخطاء في $30\%$ من النقلات ليمنح المبتدئين فرصة عادلة للفوز. |
| **🟡 Medium**<br/>*(متوسط)* | `depth = 4` | `0%` (`0.0`) | **`~12 ms`** (`0.012 s`) | يبحث نقلتين لكل لاعب للأمام دون عشوائية، يبني خططاً هجومية متوازنة ويصدّ التهديدات بسرعة لحظية. |
| **🔴 Hard**<br/>*(صعب)* | `depth = 6` | `0%` (`0.0`) | **`~111 ms`** (`0.111 s`) | يتعمق ثلاث نقلات كاملة لكل لاعب للأمام (حتى $6$ طبقات `plies`)، ما يجعله خصماً قوياً جداً بزمن استجابة سريع. |

---

## 🎮 5. أنماط اللعب وواجهات المستخدم المزدوجة (Play Modes & Dual UI: Tkinter GUI & CLI)

### 5.1 أنماط اللعب الثلاثة (`Supported Game Modes`)
يتيح ملف التشغيل الرئيسي [`main.py`](./main.py) ثلاثة أنماط متكاملة مع إمكانية إعادة اللعب أو العودة للقائمة الرئيسية في أي وقت:

| النمط (`Mode`) | الأطراف المتنافسة (`Players`) | خيارات الإعداد والتشغيل |
| :--- | :--- | :--- |
| **1. `Human vs Human`** | `HumanPlayer(ui)` ضد `HumanPlayer(ui)` | لاعبان بشريان يتناوبان إسقاط الأقراص محلياً على نفس الجهاز عبر النقر بالماوس (`GUI`) أو إدخال رقم العمود (`CLI`). |
| **2. `Human vs AI`** | `HumanPlayer(ui)` ضد `AIPlayer(level)` | يختار المستخدم مستوى صعوبة الـ `AI` (`Easy` / `Medium` / `Hard`) ويحدد **من يبدأ اللعب أولاً** (`I play first` أو `AI plays first`). |
| **3. `AI vs AI`** | `AIPlayer(level_1)` ضد `AIPlayer(level_2)` | محاكاة آلية كاملة بين وكيلين بذكاء اصطناعي لمشاهدة التكتيكات ومقارنة المستويات مع فاصل زمني سلس (`AI_DELAY = 0.3s`). |

### 5.2 مقارنة الواجهة الرسومية (`Tkinter GUI`) والواجهة النصية (`Terminal CLI`)

| الميزة التفاعلية (Feature) | الواجهة الرسومية `ui/gui.py` (`Tkinter Window`) | الواجهة الطرفية `ui/cli.py` (`Terminal CLI`) |
| :--- | :--- | :--- |
| **التصميم البصري (`Visual Theme`)** | نافذة بورتريه (`460×720`) بتصميم بطاقات مستوحى من ألعاب الموبايل: لوحة **زرقاء كلاسيكية**، أقراص **حمراء وصفراء**، وخلفية متدرجة ناعمة. | عرض نصي واضح مرقّم بالأعمدة من `1` إلى `7`، يطبع الصف السفلي (`Row 0`) في الأسفل، مع رموز `X` و `O` و `.`. |
| **آلية إدخال الحركة (`Move Input`)** | تمرير الماوس فوق أي عمود لإظهار **قرص معاينة شفاف (`Ghost Hover Preview`)** ثم النقر لإسقاطه. | كتابة رقم العمود `1` إلى `7` والضغط على Enter، مع أمر `help` للشرح و `q` للخروج. |
| **المؤثرات وتمييز الحركات (`Feedback`)** | حركة **سقوط بالجاذبية (`Gravity Drop Animation`)**، وتمييز خط الفوز بحلقة خضراء (`WIN_RING`)، وعرض **`Nodes` و `Time`** بعد كل نقلة للـ `AI`. | تمييز آخر قرص بأقواس `[X]` وخانات الفوز بنجوم `*X*`، مع طباعة إحصائيات `Nodes` و `Time` بعد كل نقلة للـ `AI`. |
| **التحكم في الجلسة (`Session Control`)** | زر **`New Game`** في أي لحظة للعودة إلى قائمة الأنماط (عبر `GameRestart`)، وزر **`Quit`** للإغلاق الآمن. | سؤال المستخدم بعد انتهاء المباراة `Play again? (y/n)` مع معالجة نظيفة لـ `Ctrl+C` (`KeyboardInterrupt`). |

---

## 🧪 6. الاختبارات القياسية وتقييم أداء الذكاء الاصطناعي (Verification Suite & AI Performance Benchmarks)

### 6.1 أثر التقليم ألفا-بيتا وترتيب الحركات على النقلة الأولى (`Plain Minimax vs Alpha-Beta`)
نتائج القياس الفعلي عبر أداة [`tests/benchmark.py`](./tests/benchmark.py) (`python tests/benchmark.py 6`):

| العمق (`Depth`) | عقد `Minimax` الصريح | زمن `Minimax` | عقد `Alpha-Beta + Order` | زمن `Alpha-Beta` | معامل التسريع (`Speed-Up`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`1`** | `8` | `0.000 s` | `8` | `0.000 s` | `0.8x` |
| **`2`** | `57` | `0.002 s` | `21` | `0.001 s` | **`2.0x`** |
| **`3`** | `400` | `0.016 s` | `82` | `0.004 s` | **`4.6x`** |
| **`4`** | `2,801` | `0.119 s` | `200` | `0.010 s` | **`11.6x`** |
| **`5`** | **`19,608`** | **`0.854 s`** | **`1,212`** | **`0.065 s`** | **`13.1x`** *(93.8% عقد أقل)* |
| **`6`** | — | — | `2,094` | `0.108 s` | — |
| **`7`** | — | — | `6,366` | `0.315 s` | — |

### 6.2 سرعة كل مستوى ودوري المقارنة المباشرة (`Per-Level Speed & Tournament`)

| المستوى (`Level`) | العمق (`Depth`) | متوسط زمن الحركة (`Avg Time`) | أبطأ حركة (`Slowest`) | متوسط العقد (`Avg Nodes`) | عدد النقلات (`Moves`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`Easy`** | `2` (`30%` random) | **`0.001 s`** (`1 ms`) | `0.002 s` | `19` | `35` |
| **`Medium`** | `4` | **`0.012 s`** (`12 ms`) | `0.043 s` | `231` | `42` |
| **`Hard`** | `6` | **`0.111 s`** (`111 ms`) | `0.434 s` | `2,265` | `37` |

**نتائج الدوري (`Round-Robin Tournament` — `6` مباريات لكل مواجهة، حركتان افتتاحيتان عشوائيتان وتبادل البداية):**

| المواجهة (`Pairing`) | فوز الأول | تعادل (`Draws`) | فوز الثاني |
| :---: | :---: | :---: | :---: |
| **`Easy` vs `Medium`** | `1` | `1` | **`4`** (`Medium`) |
| **`Easy` vs `Hard`** | `0` | `0` | **`6`** (`Hard`) |
| **`Medium` vs `Hard`** | `1` | `1` | **`4`** (`Hard`) |

### 6.3 مصفوفة التحقق والاختبارات الآلية (`Automated Test Suites`)

| ملف الاختبار (`Test Module`) | نطاق التحقق (`Verification Scope`) | النتائج المؤكدة (`Verified Assertions`) |
| :--- | :--- | :--- |
| **[`tests/test_rules.py`](./tests/test_rules.py)** | **اختبار قواعد اللعبة وثبات الحالة**<br/>*(16 Unit Tests incl. 200 Random Games)* | • وراثة `ConnectFour` من `Game`، الثوابت (`69` نافذة و `COLUMN_ORDER`)، وبدء الرقعة فارغة.<br/>• تطبيق الجاذبية، رفض العمود الممتلئ أو نهاية اللعبة بـ `ValueError`، وعدم تعديل الحالة القديمة.<br/>• كشف الفوز أفقياً ورأسياً وقطرياً (وتمييز خط من 5 أقراص)، اعتبار الفوز في النقلة الأخيرة فوزاً لا تعادلاً، وحالة تعادل كاملة معروفة.<br/>• محاكاة `200` مباراة عشوائية كاملة والتحقق من سلامة الحالة النهائية وأعداد الأقراص. |
| **[`tests/test_minimax.py`](./tests/test_minimax.py)** | **إثبات صحة `Minimax` و `Alpha-Beta`**<br/>*(12 Tests on `NimGame` & `ConnectFour`)* | • اختيار الحركة الرابحة رياضياً في لعبة `Nim` (`tests/mock_nim.py`).<br/>• تطابق قيم وقرارات `Alpha-Beta` مع `Minimax` الصريح على `Nim` و `ConnectFour`.<br/>• التقاط الفوز الفوري، صدّ التهديدات الأفقية والرأسية، وتفضيل الفوز الأسرع.<br/>• إثبات وضع الفوز الفوري أولاً في `order_actions()`، بقاء `evaluate()` أقل من `WIN_SCORE`، وزيارة `Alpha-Beta` لعقد أقل. |
| **[`tests/benchmark.py`](./tests/benchmark.py)** | **قياس السرعة والتقليم ودوري القوة**<br/>*(Speed Profiler & Tournament)* | • مقارنة `Plain Minimax` ضد `Alpha-Beta` على العمق `1–7`، قياس سرعة كل مستوى، وتشغيل دوري المقارنة بين المستويات الثلاثة. |

---

## 📁 7. هيكل المستودع وتوصيف الملفات (Repository Structure & Modules Breakdown)

```text
Connect-Four-AI/
├── ai/                             # محرك الذكاء الاصطناعي والبحث التنافسي (Adversarial Search Package)
│   ├── __init__.py
│   ├── minimax.py                  # WIN_SCORE, terminal_value, minimax_value, order_actions, alphabeta_value, minimax_decision
│   ├── evaluation.py               # دالة التقييم الموضعية evaluate() و score_window() للعمود الأوسط والـ 69 نافذة
│   └── difficulty.py               # إعدادات مستويات الصعوبة الثلاثة DIFFICULTY_LEVELS (easy, medium, hard)
├── game/                           # منطق وقواعد اللعبة وتمثيل الحالة (Core Game Domain)
│   ├── __init__.py
│   ├── constants.py                # الثوابت المشتركة: ROWS=6, COLS=7, CONNECT=4, COLUMN_ORDER, DIRECTIONS, WINDOWS (69)
│   ├── state.py                    # كلاس الحالة غير القابلة للتعديل State (@dataclass(frozen=True))
│   ├── game_interface.py           # الكلاس المجرد Game (العقد المكون من 6 دوال أساسية)
│   └── connect_four.py             # التطبيق الفعلي لقواعد اللعبة ConnectFour(Game)
├── players/                        # تمثيل اللاعبين (Polymorphic Player Abstractions)
│   ├── __init__.py
│   ├── base_player.py              # الكلاس الأب BasePlayer مع واجهة choose_action(game, state)
│   ├── human_player.py             # اللاعب البشري HumanPlayer (يقرأ الحركة عبر ui.get_move)
│   └── ai_player.py                # وكيل الذكاء الاصطناعي AIPlayer (يربط الصعوبة بـ minimax_decision ويسجل last_stats)
├── controller/                     # إدارة تدفق المباراة (Game Loop Controller)
│   ├── __init__.py
│   └── game_loop.py                # حلقة اللعب الرئيسية play_game()، دالة describe_move() واستثناء GameRestart
├── ui/                             # واجهات التفاعل مع المستخدم (Pluggable Frontends)
│   ├── __init__.py
│   ├── gui.py                      # الواجهة الرسومية Tkinter GUI بتصميم الموبايل وحركة السقوط بالجاذبية
│   └── cli.py                      # الواجهة الطرفية النصية CLI ومحلل الأعمدة parse_action()
├── tests/                          # الاختبارات الآلية وقياس الأداء (Verification & Benchmarks)
│   ├── mock_nim.py                 # لعبة Nim التجريبية لاختبار محرك الذكاء الاصطناعي باستقلالية
│   ├── test_rules.py               # 16 اختباراً لقواعد Connect Four شاملةً محاكاة 200 مباراة عشوائية
│   ├── test_minimax.py             # 12 اختباراً لصحة Minimax و Alpha-Beta و Move Ordering و التقييم
│   └── benchmark.py                # قياس سرعة الحركات، أثر التقليم، ودوري المقارنة بين المستويات
├── docs/                           # ملفات التوثيق والشرح بصيغة PDF (Documentation PDFs)
│   ├── Connect Four.pdf            # ملخص فكرة المشروع والقواعد والذكاء الاصطناعي ومستويات الصعوبة
│   └── شرح_Connect_Four_سطر_سطر.pdf    # شرح الكود كامل سطر سطر بالعامية المصرية (34 صفحة)
├── CONTRACT.md                     # وثيقة العقد الهندسي المشترك وتسمية الوحدات للفريق
├── main.py                         # نقطة الدخول الرئيسية لاختيار الواجهة ونمط اللعب والصعوبة
├── .gitignore                      # استبعاد ملفات الكاش وبيئات التطوير (__pycache__, .vscode, .idea)
└── README.md                       # التوثيق الهندسي الشامل للمشروع (هذا الملف)
```

---

## 🚀 8. دليل التشغيل السريع والأوامر (Installation, Quick-Start & Execution Guide)

لا يحتاج المشروع إلى تثبيت أي مكتبات خارجية (`No pip install required`)؛ فهو يعمل مباشرةً باستخدام مكتبات **Python 3** القياسية (بما في ذلك `tkinter` المدمجة مع بايثون).

### 8.1 استنساخ المستودع والدخول للمجلد (`Clone Repository`)
```bash
git clone https://github.com/Mohamed-Tamer-Ai/Connect-Four-AI.git
cd Connect-Four-AI
```

### 8.2 تشغيل اللعبة (`Run the Game`)
يمكنك تشغيل اللعبة بثلاث طرق مرنة عبر [`main.py`](./main.py):

```bash
# 1. تشغيل الواجهة الرسومية مباشرةً (Recommended - Mobile-Style GUI Window)
python main.py gui

# 2. تشغيل واجهة الطرفية النصية مباشرةً (Terminal CLI Mode)
python main.py cli

# 3. التشغيل التفاعلي (يسألك عند البدء عن اختيار Terminal أو Window GUI)
python main.py
```

> **💡 طريقة إدخال الحركات أثناء اللعب:**
> - **في الواجهة الرسومية (`GUI`):** مرّر الماوس فوق أي عمود لمعاينة القرص ثم انقر لإسقاطه بالجاذبية. اضغط **`New Game`** في أي وقت للعودة لقائمة الأنماط أو **`Quit`** للخروج.
> - **في الواجهة النصية (`CLI`):** أدخل رقم العمود من **`1` إلى `7`** واضغط Enter لإسقاط القرص. اكتب `help` لعرض التعليمات أو `q` لإنهاء اللعبة.

### 8.3 تشغيل الاختبارات وقياس أداء الذكاء الاصطناعي (`Run Tests & Benchmarks`)
```bash
# تشغيل اختبارات قواعد اللعبة ومحاكاة 200 مباراة عشوائية كاملة
python tests/test_rules.py

# تشغيل اختبارات التحقق من خوارزمية Minimax والتقليم Alpha-Beta (على Nim و Connect Four)
python tests/test_minimax.py

# تشغيل قياس سرعة المستويات وأثر التقليم ودوري المقارنة (الافتراضي: 10 مباريات لكل مواجهة)
python tests/benchmark.py

# أو تحديد عدد المباريات لكل مواجهة (مثلاً 6 أو 20 مباراة)
python tests/benchmark.py 20
```

---

## 👥 9. فريق العمل والإشراف الأكاديمي (Project Team — Team #3 & Academic Supervision)

**كلية الحاسبات والذكاء الاصطناعي — جامعة بنها (`Faculty of Computers and Artificial Intelligence — Benha University, BFCAI`)**  
*الفرقة الثالثة — قسم الذكاء الاصطناعي (`Third Year • Artificial Intelligence Department`)*

| # | اسم عضو الفريق بالكامل (Team Member Name) | English Name | Section (السكشن) | Sec. BN (الرقم) |
| :-: | :--- | :--- | :-: | :-: |
| **1** | **محمد اكرم عبد المجيد محمد عبد الحميد** | Mohamed Akram Abd El-Mageed | سكشن 3 | رقم 5 |
| **2** | **محمد تامر محمد على الشيخ** | Mohamed Tamer Mohamed Elsheikh | سكشن 3 | رقم 6 |
| **3** | **محمد صبحى ابراهيم على عيد** | Mohamed Sobhy Ibrahim Ali | سكشن 3 | رقم 10 |
| **4** | **محمود محمد محمود محمد ابراهيم** | Mahmoud Mohamed Mahmoud | سكشن 3 | رقم 14 |
| **5** | **مريم محمد محمد لطفى صالح** | Mariam Mohamed Mohamed Lotfy | سكشن 3 | رقم 16 |
| **6** | **معاذ ابراهيم عطيه عبد السلام** | Mooaz Ebrahiem Attia | سكشن 3 | رقم 17 |
| **7** | **هبه الله محمد على فارس** | Heba Allah Mohamed Ali Fares | سكشن 4 | رقم 5 |

---

<div align="center">
  <b>Academic Supervision (تحت إشراف):</b><br/>
  👩‍🏫 <b>Dr. Esraa Abdelhamid (د. إسراء عبد الحميد)</b> &nbsp;|&nbsp; 👩‍💻 <b>Eng. Menna Youssif (م. منة يوسف)</b><br/>
  <i>Artificial Intelligence Course — Faculty of Computers and Artificial Intelligence, Benha University (2026)</i>
</div>
