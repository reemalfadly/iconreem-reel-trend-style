[![iconreem-reel trend style: عشرة ستايلات لريلك](https://reemalfadly.github.io/iconreem-reel-trend-style/og.jpg)](https://reemalfadly.github.io/iconreem-reel-trend-style/)

# iconreem-reel trend style

عشرة ستايلات ريلز رائجة، مكتوبة للعربية من اليمين، تعمل داخل Claude Code. لكل ستايل وصفة كاملة، ومعها أداة تصوير دقيقة تُخرج فيديو 1080×1920.

*Ten trending 9:16 reel styles built for right-to-left Arabic, running inside Claude Code, with a deterministic renderer.*

**[شاهد الستايلات العشرة متحركة في صفحة الإضافة](https://reemalfadly.github.io/iconreem-reel-trend-style/)**

| الأمر | الستايل |
|---|---|
| `/iconreem-reel-trend-style:documentary` | وثائقي: خريطة ومسار يُرسم مع الحكاية وشخصية قصاصة |
| `/iconreem-reel-trend-style:stickman` | ستيك مان يمثّل الفكرة ويبني تقدّمها |
| `/iconreem-reel-trend-style:kinetic` | كلام متحرك، الكلمة هي البطل |
| `/iconreem-reel-trend-style:collage` | كولاج قص ولصق |
| `/iconreem-reel-trend-style:handdrawn` | رسم باليد أمام المشاهد |
| `/iconreem-reel-trend-style:apple-style` | عرض منتج نظيف على طريقة مؤتمرات الإطلاق |
| `/iconreem-reel-trend-style:sketch-to-real` | من الرسمة إلى الواقع |
| `/iconreem-reel-trend-style:paper-popup` | ورق منبثق ثلاثي الأبعاد |
| `/iconreem-reel-trend-style:year-wrapped` | حصاد السنة، بطاقات أرقام |
| `/iconreem-reel-trend-style:game-quest` | واجهة لعبة، والعمل مهمة |

## التثبيت من تطبيق Claude على الكمبيوتر (بلا طرفية)

افتح تطبيق Claude، وادخل تبويب **Code**، واختر مجلدًا للعمل، ثم أرسل هذه الرسالة:

> ثبّت لي ستايلات الريلز من هذا المستودع في GitHub: `reemalfadly/iconreem-reel-trend-style`
>
> ١) أضفه متجرَ إضافات وثبّت منه الإضافة التي تحمل اسمه. وإن تعذّر ذلك فنزّل المستودع إلى مجلد باسمه في مجلدي.
>
> ٢) افحص متطلبات التصوير، واستأذنّي قبل تثبيت أي شيء ناقص.
>
> ٣) ثم اعرض عليّ الستايلات لأختار منها.

بعد التثبيت افتح محادثة جديدة، واكتب `/` واختر الستايل، أو اطلب بكلامك العادي: «ريل كولاج عن متجري».

## التثبيت بالأوامر (للمبرمجين)

```
/plugin marketplace add reemalfadly/iconreem-reel-trend-style
/plugin install iconreem-reel-trend-style@iconreem-reels
```

## المتطلبات

- [Claude Code](https://claude.com/claude-code) باشتراك Claude مدفوع، على كمبيوتر (لا يعمل من الهاتف)
- Node.js 18 فأحدث، وffmpeg، وPython 3 مع numpy
- مكتبة puppeteer داخل مجلد الريل: `npm i puppeteer`

## الاستعمال

اكتب مثلًا:

```
/iconreem-reel-trend-style:kinetic ريل عن متجري للقهوة المختصة، والرسالة: القهوة تبدأ من حبّة.
```

## ما بداخلها

- `skills/` وصفة كل ستايل
- `references/common.md` القواعد المشتركة: الخط العربي، والمناطق الآمنة، وعقد المشهد، والفحص
- `tools/` قالب المشهد، وأداة التصوير `render.mjs`، والمؤثرات الصوتية القصيرة `sfx.py`

## تنويه

الأدوات المعتمَد عليها (puppeteer وffmpeg وnumpy وخطوط Google) مشاريع مستقلة بتراخيصها. ولا صلة لستايل `apple-style` بشركة Apple.

من إعداد **م. ريم الفضلي** · [iconreem.com](https://iconreem.com) · الترخيص: MIT
