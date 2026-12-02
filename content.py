LEVELS = [
("المستوى الأول: أساسيات البرمجة", [
("ما هي البرمجة؟","البرمجة هي كتابة تعليمات واضحة للحاسوب لحل مشكلة. نفكر في المدخلات والمعالجة والمخرجات، ثم نقسم المشكلة إلى خطوات صغيرة.","# برنامج يرحب بالمستخدم\nname = 'Mona'\nprint('Hello,', name)","السطر الأول تعليق لا ينفّذ. عرّفنا name كنص، ثم استخدمنا print لعرض تحية."),
("ما هي Python؟","Python لغة عالية المستوى، سهلة القراءة، وتُستخدم في الأتمتة وتحليل البيانات والويب والذكاء الاصطناعي.","print('Python is running!')","print تستقبل قيمة وتعرض تمثيلها في نافذة الإخراج."),
("بيئة العمل","اكتب الكود في ملف بامتداد py وشغّله بالمفسر. جرّب تعديل السطر ثم أعد التشغيل.","message = 'My first program'\nprint(message)","أنشأنا متغيرًا نصيًا ثم عرضناه."),
("المتغيرات وأنواع البيانات","المتغير اسم يشير إلى قيمة. أشهر الأنواع int و float و str و bool.","age = 20\nheight = 1.75\nname = 'Ali'\nactive = True\nprint(type(age), type(name))","كل إسناد يربط اسمًا بقيمة. type يعرض نوع القيمة."),
("العمليات الحسابية","تدعم Python الجمع والطرح والضرب والقسمة والقسمة الصحيحة وباقي القسمة والأس.","a, b = 17, 5\nprint(a + b, a // b, a % b, a ** 2)","// قسمة صحيحة، % باقي القسمة، ** للأس."),
("النصوص Strings","النصوص سلاسل من الأحرف. يمكن دمجها وتقطيعها واستخدام دوال مثل lower و strip.","name = '  Python  '\nprint(name.strip().lower())","strip تحذف الفراغات الطرفية ثم lower تحول الأحرف إلى صغيرة."),
("إدخال البيانات","input تقرأ نصًا من المستخدم. حوّل الناتج إلى int أو float عند الحاجة.","age = int(input('Age: '))\nprint(age + 1)","input تعيد str؛ لذلك استخدمنا int قبل إجراء الجمع."),
("الشروط","تسمح if و elif و else باختيار مسار حسب تحقق شرط منطقي.","score = 82\nif score >= 85:\n    print('Excellent')\nelif score >= 50:\n    print('Pass')\nelse:\n    print('Try again')","يُنفّذ أول فرع يتحقق شرطه. المسافات البادئة جزء من بناء اللغة."),
("حلقة for","تكرّر for على عناصر تسلسل مثل list أو range.","for number in range(1, 4):\n    print(number)","range(1, 4) ينتج 1 و2 و3، وفي كل دورة تتغير number."),
("حلقة while","تستمر while ما دام الشرط True. حدّث الحالة لتجنب الحلقة اللانهائية.","count = 3\nwhile count > 0:\n    print(count)\n    count -= 1","نطرح واحدًا كل دورة حتى يصبح الشرط غير محقق."),
("القوائم Lists","القائمة مجموعة مرتبة قابلة للتعديل وتبدأ فهارسها من صفر.","tasks = ['study', 'read']\ntasks.append('practice')\nprint(tasks[0], len(tasks))","append تضيف عنصرًا للنهاية وlen تعيد عدد العناصر."),
("Tuples و Sets و Dictionaries","tuple مرتبة غير قابلة للتعديل، set تحفظ عناصر فريدة، وdict تربط مفتاحًا بقيمة.","point = (3, 4)\ntags = {'python', 'code', 'python'}\nuser = {'name': 'Sara', 'age': 21}\nprint(point, tags, user['name'])","أنشأنا الأنواع الثلاثة؛ set أزالت التكرار تلقائيًا.")
]),
("المستوى الثاني: البرمجة المتوسطة", [
("الدوال Functions","الدالة تجمع خطوات قابلة لإعادة الاستخدام. استخدم return لإرجاع نتيجة.","def area(width, height):\n    return width * height\nprint(area(4, 3))","def تعرّف الدالة، والمعاملان يستقبلان القيم، وreturn تعيد الناتج."),
("Parameters و Arguments","Parameters أسماء داخل تعريف الدالة، وarguments هي القيم المرسلة عند الاستدعاء. يمكن استخدام قيم افتراضية وكلمات مفتاحية.","def greet(name, prefix='Hello'):\n    print(prefix, name)\ngreet('Omar', prefix='Welcome')","prefix له قيمة افتراضية، واستدعاء الدالة مرر قيمة باسم المعامل."),
("Lambda","lambda تنشئ دالة صغيرة مجهولة، وغالبًا تستخدم مع sorted أو map.","prices = [5, 2, 9]\nprint(sorted(prices, key=lambda x: -x))","دالة lambda تعيد سالب العنصر ليكون الترتيب تنازليًا."),
("الملفات","استخدم with لفتح الملفات وإغلاقها تلقائيًا. جرّب على ملفاتك الخاصة.","with open('notes.txt', 'w', encoding='utf-8') as file:\n    file.write('Learn Python')\nwith open('notes.txt', encoding='utf-8') as file:\n    print(file.read())","فتحنا الملف للكتابة ثم القراءة مع تحديد UTF-8."),
("معالجة الأخطاء","try/except تعالج الحالات المتوقعة بدل انهيار البرنامج. لا تلتقط Exception بلا داعٍ.","try:\n    value = int('abc')\nexcept ValueError:\n    print('Please enter a number')","التحويل يرفع ValueError؛ التقطنا هذا النوع تحديدًا."),
("Modules و Packages","module ملف Python يمكن استيراده. package مجلد ينظم عدة وحدات.","import math\nprint(math.sqrt(81))","استوردنا وحدة math واستخدمنا دالة الجذر."),
("التواريخ","توفر datetime أنواعًا للتاريخ والوقت والفروق الزمنية.","from datetime import date\nprint(date.today().isoformat())","date.today يعيد تاريخ اليوم وisoformat يحوله لنص معياري."),
("List Comprehensions","صياغة مختصرة لإنشاء قائمة من iterable مع إمكانية شرط.","squares = [n*n for n in range(6) if n % 2 == 0]\nprint(squares)","مررنا على الأعداد واخترنا الزوجي ثم حسبنا مربعه."),
("JSON","JSON صيغة نصية شائعة لتبادل البيانات. json يحول بين النص وهياكل Python.","import json\ndata = {'name': 'Lina', 'score': 95}\ntext = json.dumps(data)\nprint(json.loads(text)['score'])","dumps يحول إلى JSON وloads يعيد قاموس Python."),
("مقدمة OOP","البرمجة الكائنية تجمع البيانات والسلوك داخل class. الكائن نسخة من الصنف.","class Dog:\n    def speak(self):\n        return 'Woof'\npet = Dog()\nprint(pet.speak())","عرّفنا صنفًا ثم أنشأنا كائنًا واستدعينا method.")
]),
("المستوى الثالث: البرمجة المتقدمة", [
("Classes و Objects","الصنف قالب يحدد الخصائص والطرق، والكائن instance منه. __init__ يهيئ الحالة.","class User:\n    def __init__(self, name):\n        self.name = name\nu = User('Nour')\nprint(u.name)","self يشير للكائن الحالي، وتهيئة الاسم تحفظه في خاصية."),
("Inheritance","الوراثة تسمح لصنف مشتق بإعادة استخدام وتوسيع صنف أساسي.","class Animal:\n    def move(self): return 'moving'\nclass Bird(Animal):\n    def fly(self): return 'flying'\nprint(Bird().move())","Bird يرث move من Animal ويضيف fly."),
("Encapsulation","التغليف ينظم الوصول للحالة. الشرطة السفلية إشارة اصطلاحية وليست حماية أمنية.","class Account:\n    def __init__(self): self._balance = 0\n    def deposit(self, amount):\n        if amount > 0: self._balance += amount\n    def balance(self): return self._balance\na = Account(); a.deposit(20)\nprint(a.balance())","الحالة داخلية ونعدّلها عبر method تتحقق من صحة المبلغ."),
("Polymorphism","تعدد الأشكال يعني التعامل مع كائنات مختلفة عبر واجهة سلوكية مشتركة.","class Cat:\n    def sound(self): return 'meow'\nclass Cow:\n    def sound(self): return 'moo'\nfor animal in (Cat(), Cow()): print(animal.sound())","استدعينا الواجهة نفسها sound على نوعين مختلفين."),
("Decorators","المزيّن يغلّف دالة لإضافة سلوك دون تعديل جسمها.","def announce(fn):\n    def wrapper():\n        print('Start'); fn(); print('End')\n    return wrapper\n@announce\ndef work(): print('Working')\nwork()","@announce يعادل work = announce(work)."),
("Generators و Iterators","المولّد ينتج القيم عند الطلب باستخدام yield، ما يقلل استهلاك الذاكرة.","def countdown(n):\n    while n:\n        yield n\n        n -= 1\nprint(list(countdown(3)))","yield توقف مؤقتًا وتحفظ حالة الدالة لاستكمالها لاحقًا."),
("Context Managers","إدارة السياق تضمن تنفيذ التنظيف عند الخروج من with حتى عند حدوث خطأ.","with open('sample.txt', 'w') as f:\n    f.write('safe close')\nprint('done')","with يستدعي بروتوكول إدارة السياق لإغلاق الملف."),
("Regular Expressions","التعبيرات النمطية تبحث عن أنماط نصية. استخدمها للتحقق والاستخراج بحذر.","import re\ntext = 'Order 482 and 915'\nprint(re.findall(r'\\d+', text))","\\d+ يطابق سلسلة من رقم واحد أو أكثر."),
("APIs محليًا","API واجهة للتواصل بين البرامج. دون إنترنت يمكن محاكاة مفهوم الطلب/الاستجابة بدوال وبيانات محلية.","def get_user(user_id):\n    store = {1: {'name': 'Maha'}}\n    return store.get(user_id)\nprint(get_user(1))","هذه محاكاة محلية لفكرة API وليست اتصال HTTP خارجيًا."),
("Threads و Processes","Thread مناسب لأعمال الانتظار غالبًا؛ Process يعزل الذاكرة ويستفيد من أنوية متعددة لبعض الأعمال.","from threading import Thread\ndef task(): print('task done')\nt = Thread(target=task); t.start(); t.join()","أنشأنا خيطًا ثم بدأناه وانتظرنا اكتماله."),
("Async Programming","asyncio تنظم مهام الإدخال والإخراج غير المتزامنة دون إنشاء thread لكل مهمة.","import asyncio\nasync def main():\n    print('async task')\nasyncio.run(main())","async def تنشئ coroutine وasyncio.run يشغّلها."),
("Type Hints و Testing","تلميحات الأنواع توضح العقود. الاختبارات تتحقق من السلوك المتوقع.","def add(a: int, b: int) -> int:\n    return a + b\nassert add(2, 3) == 5\nprint('tests passed')","الأنواع للتوثيق وأدوات الفحص، وassert يتحقق من النتيجة.")
]),
("المستوى الرابع: Python للاحتراف", [
("Clean Code","اختر أسماء واضحة، واجعل الدوال قصيرة، وافصل المسؤوليات، وتجنب التكرار.","def calculate_total(prices):\n    return sum(prices)\nprint(calculate_total([10, 20, 5]))","اسم الدالة يشرح مقصدها وتؤدي مهمة واحدة."),
("SOLID و Design Patterns","SOLID مبادئ لتقليل الترابط. ابدأ بمسؤولية واحدة وحقن الاعتماديات بدل التشابك.","class EmailSender:\n    def send(self, message):\n        return f'Sent: {message}'\nclass Notification:\n    def __init__(self, sender): self.sender = sender\n    def notify(self, text): return self.sender.send(text)\nprint(Notification(EmailSender()).notify('Hi'))","Notification تعتمد على كائن يوفّر send بدل إنشاء الاعتماد داخليًا."),
("Data Structures & Algorithms","اختر البنية حسب العمليات المطلوبة. القاموس يوفر بحثًا متوسطه قريب من O(1).","scores = {'Ali': 90, 'Mona': 96}\nprint(scores.get('Mona'))","استخدمنا dict للبحث بالمفتاح بدل المرور على قائمة."),
("تحسين الأداء","قِس أولًا باستخدام timeit أو cProfile، ثم حسّن موضع الاختناق لا التخمين.","from timeit import timeit\nresult = timeit('sum(range(1000))', number=1000)\nprint(round(result, 4))","timeit يقيس تكرار تعبير ويعيد الزمن بالثواني."),
("Git وإدارة المشاريع","Git يتتبع تغييرات الملفات محليًا. أوامر البداية: git init وgit status وgit add وgit commit.","# أوامر في الطرفية وليس داخل مفسر Python\n# git init\n# git add .\n# git commit -m \"Initial commit\"","هذه أوامر shell. يمكن استخدام Git دون GitHub أو اتصال إنترنت.")
]),
("المستوى الخامس: التخصصات العملية", [
("Automation","الأتمتة تربط خطوات متكررة ببرنامج. ابدأ بمهام ملفات محلية مع معاينة قبل التعديل.","from pathlib import Path\nfor p in Path('.').glob('*.txt'):\n    print(p.name, p.stat().st_size)","Path يبحث عن ملفات txt في المجلد الحالي ويعرض أسماءها وأحجامها."),
("Data Analysis","تحليل البيانات يبدأ بفهم الأعمدة والقيم المفقودة والتوزيعات. يمكن استخدام CSV بالمكتبات القياسية.","import csv\nfrom io import StringIO\nrows = csv.DictReader(StringIO('name,score\\\\nAli,80\\\\nMona,95'))\nfor row in rows: print(row['name'], row['score'])","قرأنا CSV من نص محلي. يمكن إضافة NumPy وPandas وMatplotlib بعد تثبيتها."),
("Cybersecurity Lab","استخدم Python لتحليل ملفات وسجلات تملكها. هذا المختبر محلي وآمن ولا ينفذ فحصًا على أهداف خارجية.","from pathlib import Path\nsample = 'INFO login ok\\\\nWARN retry\\\\nERROR disk full'\nfor line in sample.splitlines():\n    if 'ERROR' in line: print('Alert:', line)","حللنا سجلًا تجريبيًا داخل الذاكرة دون اتصال أو استهداف شبكة."),
("Web Development","Flask وDjango أطر لبناء تطبيقات ويب. هذا المثال يوضح دالة معالجة محلية دون خادم.","def home_page(username):\n    return f'<h1>Welcome {username}</h1>'\nprint(home_page('Learner'))","الدالة تنتج HTML كنص؛ لتشغيل Flask ثبّت الحزمة محليًا أولًا."),
("Artificial Intelligence","تعلم الآلة يتعلم أنماطًا من بيانات تدريب. يمكن تجربة نموذج sklearn محليًا بعد تثبيت المكتبات.","# مثال مفاهيمي: بيانات تدريب بسيطة\ntraining_hours = [1, 2, 3]\nexam_scores = [50, 60, 70]\nprint('samples:', len(training_hours))","البيانات محلية. يتطلب Scikit-learn تثبيت الحزمة والاعتماديات مسبقًا.")
])
]

QUIZZES = [
    ("ما نوع القيمة 3.14؟", ["int","float","str","bool"], 1, "الأعداد العشرية من النوع float."),
    ("أي كلمة تُعرّف دالة؟", ["func","define","def","lambda"], 2, "الكلمة الأساسية لتعريف الدوال هي def."),
    ("ما ناتج 10 % 3؟", ["3","1","0","10"], 1, "باقي قسمة 10 على 3 يساوي 1."),
    ("أي بنية تخزن أزواج مفتاح وقيمة؟", ["list","tuple","set","dict"], 3, "القاموس dict يربط المفاتيح بالقيم."),
    ("ما فائدة with عند فتح ملف؟", ["تسريع المعالج","إغلاق آمن تلقائيًا","تشفير الملف","حذف الملف"], 1, "مدير السياق يغلق المورد عند الخروج.")
]

PROJECTS = [
("آلة حاسبة","مبتدئ","قراءة مدخلين وإجراء عملية حسابية مع معالجة القسمة على صفر.","تعلم الإدخال والشروط والدوال.", "def calculate(a, op, b):\n    if op == '+': return a + b\n    if op == '-': return a - b\n    if op == '*': return a * b\n    if op == '/' and b != 0: return a / b\n    raise ValueError('Invalid operation')\nprint(calculate(8, '/', 2))"),
("لعبة تخمين الأرقام","مبتدئ","ولّد رقمًا عشوائيًا واطلب التخمين مع تلميحات أعلى/أقل.","تعلم الحلقات والشروط والاستيراد.", "import random\nsecret = random.randint(1, 10)\nwhile True:\n    guess = int(input('Guess 1-10: '))\n    if guess == secret:\n        print('Correct!'); break\n    print('Higher' if guess < secret else 'Lower')"),
("قائمة مهام","مبتدئ","إضافة المهام وعرضها وحذفها من قائمة.","تعلم القوائم والحلقات.", "tasks = []\ntasks.append('Study Python')\ntasks.append('Practice')\nfor index, task in enumerate(tasks, 1):\n    print(index, task)"),
("مدير مصروفات CSV","متوسط","سجل المصروفات محليًا في CSV واجمع الإجمالي.","تعلم الملفات وCSV.", "import csv\nfrom pathlib import Path\nrows = [{'item':'Book','amount':120}, {'item':'Food','amount':80}]\nwith Path('expenses.csv').open('w', newline='', encoding='utf-8') as f:\n    writer = csv.DictWriter(f, fieldnames=['item','amount'])\n    writer.writeheader(); writer.writerows(rows)\nprint(sum(int(r['amount']) for r in rows))"),
("محلل سجلات محلي","متقدم","استخرج أسطر ERROR من سجل تجريبي أو ملف تملكه.","تعلم النصوص ومعالجة السجلات.", "log = ['INFO started', 'ERROR failed', 'WARN retry']\nerrors = [line for line in log if line.startswith('ERROR')]\nprint('\\n'.join(errors))")
]
