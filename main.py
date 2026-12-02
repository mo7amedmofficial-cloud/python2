
import io, contextlib, traceback, sqlite3
from pathlib import Path
from datetime import datetime
from kivy.app import App
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.progressbar import ProgressBar
from kivy.utils import platform
from content import LEVELS, QUIZZES, PROJECTS

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    def ar(s): return get_display(arabic_reshaper.reshape(str(s)))
except Exception:
    def ar(s): return str(s)

def database_path():
    if platform == "android":
        from android.storage import app_storage_path
        folder = Path(app_storage_path())
    else:
        folder = Path.home() / ".python_master_academy"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "academy.db"

class Store:
    def __init__(self):
        self.db = sqlite3.connect(str(database_path()))
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS progress(id TEXT PRIMARY KEY, done INTEGER);
        CREATE TABLE IF NOT EXISTS snippets(id INTEGER PRIMARY KEY, title TEXT, code TEXT, created TEXT);
        CREATE TABLE IF NOT EXISTS quizzes(id INTEGER PRIMARY KEY, question TEXT, correct INTEGER, created TEXT);
        CREATE TABLE IF NOT EXISTS projects(title TEXT PRIMARY KEY, done INTEGER);
        """)
        self.db.commit()
    def mark(self, key):
        self.db.execute("INSERT OR REPLACE INTO progress VALUES(?,1)", (key,)); self.db.commit()
    def done(self, key):
        x = self.db.execute("SELECT done FROM progress WHERE id=?", (key,)).fetchone()
        return bool(x and x[0])
    def save(self, code):
        self.db.execute("INSERT INTO snippets(title,code,created) VALUES(?,?,?)",
                        ("Mobile code", code, datetime.now().isoformat())); self.db.commit()
    def quiz(self, q, ok):
        self.db.execute("INSERT INTO quizzes(question,correct,created) VALUES(?,?,?)",
                        (q, int(ok), datetime.now().isoformat())); self.db.commit()
    def project(self, title):
        self.db.execute("INSERT OR REPLACE INTO projects VALUES(?,1)", (title,)); self.db.commit()
    def stats(self):
        q = lambda t: self.db.execute(f"SELECT COUNT(*) FROM {t}" + (" WHERE done=1" if t in ("progress","projects") else " WHERE correct=1" if t=="quizzes" else "")).fetchone()[0]
        return q("progress"), q("quizzes"), q("projects")

class Academy(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation="vertical", padding=dp(8), spacing=dp(6), **kw)
        self.store = Store()
        self.current = None
        self.qindex = 0
        self.add_widget(self.lbl("Python Master Academy", 22, 48))
        nav = GridLayout(cols=3, size_hint_y=None, height=dp(45), spacing=dp(4))
        for title, target in [("الرئيسية","home"),("الدروس","lessons"),("المختبر","lab"),
                              ("اختبار","quiz"),("المشاريع","projects"),("حول","about")]:
            b = Button(text=ar(title), background_normal="", background_color=(.16,.37,.65,1))
            b.bind(on_release=lambda _, t=target: self.go(t)); nav.add_widget(b)
        self.add_widget(nav)
        self.sm = ScreenManager()
        for name, fn in [("home",self.home),("lessons",self.lessons),("lab",self.lab),
                         ("quiz",self.quiz),("projects",self.projects),("about",self.about)]:
            s = Screen(name=name); s.add_widget(fn()); self.sm.add_widget(s)
        self.add_widget(self.sm)
        self.go("home")

    def lbl(self, text, size=16, height=48):
        return Label(text=ar(text), font_size=dp(size), color=(.92,.94,.98,1),
                     size_hint_y=None, height=dp(height), halign="right", valign="middle",
                     text_size=(Window.width-dp(28), None))
    def page(self):
        return BoxLayout(orientation="vertical", spacing=dp(6), padding=dp(4))
    def scroll(self, widget):
        s=ScrollView(do_scroll_x=False); s.add_widget(widget); return s
    def go(self, name):
        self.sm.current=name
        if name=="home": self.refresh()
    def home(self):
        b=self.page(); b.add_widget(self.lbl("لوحة التحكم",21))
        self.stats=self.lbl("",17,140); b.add_widget(self.stats)
        self.bar=ProgressBar(max=100,size_hint_y=None,height=dp(18)); b.add_widget(self.bar)
        b.add_widget(self.lbl("ابدأ بالدروس ثم جرّب الأمثلة في مختبر Python.",15,80))
        b.add_widget(Button(text=ar("ابدأ التعلم"),size_hint_y=None,height=dp(48),
                            on_release=lambda *_:self.go("lessons")))
        return b
    def refresh(self):
        done, quizzes, projects=self.store.stats()
        total=sum(len(ls) for _,ls in LEVELS)
        pct=int(done*100/total) if total else 0
        self.stats.text=ar(f"إنجاز المنهج: {pct}%\\nالدروس المكتملة: {done}/{total}\\nالإجابات الصحيحة: {quizzes}\\nالمشاريع المكتملة: {projects}")
        self.bar.value=pct
    def lessons(self):
        b=self.page(); b.add_widget(self.lbl("المناهج والدروس",20))
        items=GridLayout(cols=1,spacing=dp(3),size_hint_y=None); items.bind(minimum_height=items.setter("height"))
        self.detail=TextInput(text=ar("اختر درسًا من القائمة"),readonly=True,size_hint_y=None,height=dp(230),
                              background_color=(.10,.13,.20,1),foreground_color=(1,1,1,1))
        for level, lessons in LEVELS:
            items.add_widget(self.lbl(level,16,40))
            for title, explanation, code, detail in lessons:
                key=f"{level}|{title}"
                prefix="✓ " if self.store.done(key) else ""
                btn=Button(text=ar(prefix+title),size_hint_y=None,height=dp(42),
                           background_normal="",background_color=(.10,.13,.20,1))
                btn.bind(on_release=lambda _, x=(key,title,explanation,code,detail):self.select_lesson(x))
                items.add_widget(btn)
        b.add_widget(self.scroll(items)); b.add_widget(self.detail)
        row=GridLayout(cols=2,size_hint_y=None,height=dp(46),spacing=dp(4))
        row.add_widget(Button(text=ar("إكمال الدرس"),on_release=self.complete))
        row.add_widget(Button(text=ar("جرّب الكود"),on_release=self.to_lab))
        b.add_widget(row); return b
    def select_lesson(self,x):
        self.current=x
        _,title,explanation,code,detail=x
        self.detail.text=ar(f"{title}\\n\\nالشرح:\\n{explanation}\\n\\nمثال Python:\\n{code}\\n\\nشرح الكود:\\n{detail}\\n\\nأخطاء شائعة: راجع نوع البيانات والتهجئة والمسافات البادئة.")
    def complete(self,*_):
        if self.current:
            self.store.mark(self.current[0]); self.detail.text += ar("\\n\\nتم حفظ تقدمك."); self.refresh()
    def to_lab(self,*_):
        if self.current: self.editor.text=self.current[3]; self.go("lab")
    def lab(self):
        b=self.page(); b.add_widget(self.lbl("مختبر Python — تشغيل حقيقي",19))
        self.editor=TextInput(text="name = 'Python Learner'\\nprint('Hello,', name)",
            font_name="RobotoMono",font_size=dp(14),multiline=True,size_hint_y=.50,
            background_color=(.025,.035,.06,1),foreground_color=(.75,.94,.8,1))
        b.add_widget(self.editor)
        row=GridLayout(cols=2,size_hint_y=None,height=dp(46),spacing=dp(4))
        row.add_widget(Button(text=ar("تشغيل"),on_release=self.run_code))
        row.add_widget(Button(text=ar("حفظ الكود"),on_release=self.save_code)); b.add_widget(row)
        b.add_widget(self.lbl("Output / الأخطاء",14,32))
        self.output=TextInput(readonly=True,multiline=True,size_hint_y=.32,
                              background_color=(.10,.13,.20,1),foreground_color=(1,1,1,1))
        b.add_widget(self.output); return b
    def run_code(self,*_):
        out=io.StringIO(); ns={"__name__":"__main__"}
        try:
            with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
                exec(compile(self.editor.text,"<academy>","exec"),ns,ns)
            self.output.text=out.getvalue() or "[No output]"
        except Exception: self.output.text=out.getvalue()+traceback.format_exc()
    def save_code(self,*_):
        self.store.save(self.editor.text); self.output.text=ar("تم حفظ الكود محليًا.")
    def quiz(self):
        b=self.page(); b.add_widget(self.lbl("اختبار قصير",20))
        self.question=self.lbl("",17,80); b.add_widget(self.question)
        self.answers=GridLayout(cols=1,size_hint_y=None,height=dp(210),spacing=dp(4)); b.add_widget(self.answers)
        self.feedback=self.lbl("",15,100); b.add_widget(self.feedback)
        b.add_widget(Button(text=ar("السؤال التالي"),size_hint_y=None,height=dp(46),on_release=self.nextq))
        self.showq(); return b
    def showq(self):
        q=QUIZZES[self.qindex%len(QUIZZES)]; self.question.text=ar(q[0]); self.feedback.text=""
        self.answers.clear_widgets()
        for i,a in enumerate(q[1]):
            btn=Button(text=ar(a),background_normal="",background_color=(.10,.13,.20,1))
            btn.bind(on_release=lambda _, n=i:self.answer(n)); self.answers.add_widget(btn)
    def answer(self,n):
        q=QUIZZES[self.qindex%len(QUIZZES)]; ok=n==q[2]; self.store.quiz(q[0],ok)
        self.feedback.text=ar(("صحيح. " if ok else "غير صحيح. ")+q[3]+f"\\nالإجابة: {q[1][q[2]]}")
        self.refresh()
    def nextq(self,*_): self.qindex+=1; self.showq()
    def projects(self):
        b=self.page(); b.add_widget(self.lbl("المشاريع العملية",20))
        grid=GridLayout(cols=1,spacing=dp(8),size_hint_y=None); grid.bind(minimum_height=grid.setter("height"))
        for p in PROJECTS:
            title,level,desc,goals,code=p
            card=BoxLayout(orientation="vertical",size_hint_y=None,height=dp(205),spacing=dp(3))
            card.add_widget(self.lbl(f"{title} — {level}\\n{desc}\\nالأهداف: {goals}",14,86))
            sample=TextInput(text=code,readonly=True,size_hint_y=None,height=dp(75),
                             background_color=(.10,.13,.20,1),foreground_color=(1,1,1,1))
            card.add_widget(sample)
            btn=Button(text=ar("تحديد كمكتمل"),size_hint_y=None,height=dp(38),
                       on_release=lambda _,t=title:self.markproject(t))
            card.add_widget(btn); grid.add_widget(card)
        b.add_widget(self.scroll(grid)); return b
    def markproject(self,title): self.store.project(title); self.refresh()
    def about(self):
        b=self.page(); b.add_widget(self.lbl("حول الأكاديمية",20))
        b.add_widget(self.lbl("تعمل هذه النسخة دون إنترنت. تحفظ تقدمك وأكوادك محليًا باستخدام SQLite. تشغيل الأكواد يتم داخل مفسر Python المضمن في التطبيق.",15,150))
        b.add_widget(self.lbl("تنبيه: لا تشغّل أكوادًا غير موثوقة. المختبر ليس بيئة عزل أمني ولا يدعم input التفاعلي حاليًا. المكتبات المتخصصة تحتاج تضمينها عند بناء APK.",14,180))
        return b

class PythonMasterApp(App):
    def build(self):
        Window.clearcolor=(.055,.075,.12,1)
        return Academy()
if __name__=="__main__": PythonMasterApp().run()
