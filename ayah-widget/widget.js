const URL_AYAT = "https://raw.githubusercontent.com/buomar52-png/Design-course/main/yawmi/ayat.json";
const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const today = ctx => {
  const p = {};
  for (const { type, value } of new Intl.DateTimeFormat("en-US", { timeZone: ctx.timeZone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(new Date(ctx.now))) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });

const GROUND = { light: "#F3F5F5", dark: "#061E28" };
const INK = { light: "#121619", dark: "#F4F8F9" };
const GRAY = { light: "#4F5B61", dark: "#A9C4CD" };
const TEAL = { light: "#0E5470", dark: "#7FD3EC" };
const LIME = "#C3E66E";
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const WIDE = { maxWidth: "infinity", textAlign: "center" };

const clean = t => t.replace(/\u06DD([٠-٩]+)/g, "($1)");
const letters = t => t.replace(/[\u064B-\u065F\u0670\u06D6-\u06ED]/g, "").length;

const label = () => VStack({ align: "center", spacing: 2 },
  Text("فَذَكِّرْ بِالْقُرْآنِ", { font: 15, weight: "semibold", color: TEAL, lineLimit: 1 }),
  Capsule({ fill: LIME, width: 56, height: 4 }));
const verse = (a, size, o = {}) => Text("﴿ " + clean(a.t) + " ﴾", { font: size, weight: "semibold", color: INK, accentable: true, ...WIDE, ...o });
const ref = a => Text(a.r, { font: 13, color: GRAY, lineLimit: 1 });
// the end-of-verse mark: a teal ring that holds the verse number
const mark = (number, d, size) => ZStack({ width: d, height: d },
  Circle({ stroke: TEAL, lineWidth: 2, width: d - 2, height: d - 2 }),
  Text(number, { font: size, weight: "bold", color: TEAL, lineLimit: 1, minScale: 0.7, width: d - 8, textAlign: "center" }));
const seal = (a, d, size) => { const [name, number] = a.r.split(" · "); return HStack({ spacing: 8 }, mark(number, d, size), Text("سورة " + name, { font: 15, color: GRAY, lineLimit: 1 })); };

widget = {
  layout: 2,
  initialState: { list: [] },
  refreshMinutes: 720,
  async load(ctx) {
    const r = await fetch(URL_AYAT);
    if (!r.ok) throw new Error("HTTP " + r.status + " for the verses");
    const list = await r.json();
    if (!Array.isArray(list) || !list.length || !list[0].t) throw new Error("no verses");
    ctx.state.list = list;
  },
  timeline(ctx) { return midnights(ctx.now); },
  extraWide: ctx => widget.render(ctx),
  render(ctx) {
    const f = ctx.family, list = ctx.state.list;
    const root = { containerBackground: { linear: [GROUND, GROUND] }, tint: TEAL, color: INK, padding: 4, align: "center", ...FULL };
    if (!list.length) return VStack({ ...root, spacing: 8 }, label(), Text("تظهر الآية بعد الاتصال", { font: 13, color: GRAY, ...WIDE }));
    const i = today(ctx) - dayAt(2026, 1, 1), pick = l => l[((i % l.length) + l.length) % l.length];
    // the small size holds short verses whole: a long one gives way to a short one there
    let a = pick(list);
    if (f === "small" && letters(a.t) > 70) a = pick(list.filter(x => letters(x.t) <= 70));
    const n = letters(a.t);

    if (f === "small") {
      const size = n <= 30 ? 17 : n <= 48 ? 15 : 13;
      return VStack({ ...root, spacing: 4 }, n <= 30 ? label() : null, Spacer({ minLength: 0 }), verse(a, size), Spacer({ minLength: 0 }), ref(a));
    }
    if (f === "medium") {
      const size = n <= 40 ? 20 : n <= 70 ? 17 : n <= 100 ? 15 : 13;
      const [name, number] = a.r.split(" · ");
      return HStack({ ...root, spacing: 12 },
        VStack({ spacing: 4, align: "center", ...FULL }, n <= 70 ? label() : null, Spacer({ minLength: 0 }), verse(a, size), Spacer({ minLength: 0 }), Text("سورة " + name, { font: 13, color: GRAY, lineLimit: 1 })),
        VStack({ spacing: 6, align: "center", width: 60 }, Icon("book-open", { font: 44, style: "duotone", color: TEAL, fill: LIME }), Text("آية " + number, { font: 13, color: TEAL, lineLimit: 1, minScale: 0.8 })));
    }
    const tall = f === "extraLarge", long = n > 75;
    const size = n <= 40 ? (tall ? 34 : 28) : n <= 75 ? (tall ? 28 : 20) : n <= 115 ? 20 : 17;
    const date = new Intl.DateTimeFormat("ar-SA-u-ca-islamic-umalqura-nu-arab", { timeZone: ctx.timeZone, weekday: "long", day: "numeric", month: "long", year: "numeric" }).format(new Date(ctx.now));
    if (f === "extraWide") return HStack({ ...root, spacing: 32 },
      VStack({ spacing: 16, align: "center", width: 260, maxHeight: "infinity" }, label(), Icon("book-open", { font: 96, style: "duotone", color: TEAL, fill: LIME }), seal(a, 56, 20), Text(date, { font: 13, color: GRAY, lineLimit: 1, minScale: 0.8 })),
      verse(a, n <= 75 ? 34 : 28, { lineGap: 6, maxHeight: "infinity" }));
    return VStack({ ...root, spacing: long ? 6 : 12 }, label(),
      tall ? Icon("book-open", { font: long ? 48 : 72, style: "duotone", color: TEAL, fill: LIME }) : null,
      verse(a, size, { lineGap: long ? 1 : 4, maxHeight: "infinity" }),
      seal(a, tall ? 56 : 40, tall ? 20 : 15), long && !tall ? null : Text(date, { font: 13, color: GRAY, lineLimit: 1 }));
  },
};
