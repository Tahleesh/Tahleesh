# Tahleesh — دليل التركيب والتعديل

## 1. التركيب

فكّ ضغط ملف ZIP في مجلد جديد. تأكد من وجود `README.md` و`assets` و`.github` مباشرة داخل المجلد، وليس داخل مجلد إضافي في المستودع.

افتح CMD أو PowerShell داخل المجلد ونفّذ (على افتراض أن المستودع فارغ كما ذكرت):

```bash
git init -b main
git add .
git commit -m "Create animated Tahleesh profile"
git remote add origin https://github.com/Tahleesh/Tahleesh.git
git push -u origin main
```

إذا طلب منك Git المصادقة، أكمل تسجيل الدخول بالطريقة المعتادة. لا تضع كلمة مرور أو Token في الملفات. إذا كان المستودع يحتوي على commit بالفعل، اعمل clone له أولاً وانسخ الملفات إليه ثم commit وpush بدلاً من استخدام الأمر git init. لا تستخدم force push.

بعد نجاح الرفع، تأكد من أن المستودع عام وأن README.md موجود في جذر الفرع الافتراضي، ثم افتح:
https://github.com/Tahleesh

## 2. تفعيل حركة المساهمات

- افتح مستودع Tahleesh/Tahleesh، ثم تبويب Actions.
- إذا ظهر طلب تفعيل GitHub Actions، فعّله.
- اختر Refresh contribution orbit، واضغط Run workflow على الفرع الافتراضي.
- بعد اكتمال التشغيل بنجاح، سيُستبدَل assets/contributions.gif الذي يظهر رسالة انتظار بصورة متحركة تعتمد على تقويم المساهمات المتاح من GitHub.
- التحديث مجدول يومياً الساعة 03:17 UTC، وقد يتأخر تشغيل المهمة بحسب GitHub؛ ويمكن تشغيلها يدوياً متى شئت.
- لا يلزم إنشاء Personal Access Token. المهمة تستخدم github.token قصير العمر وتطلب صلاحية contents: write لرفع الصورة فقط.
- إذا فشلت خطوة git push بسبب 403، راجع Settings → Actions → General → Workflow permissions وسياسات الفرع الافتراضي. اسمح بالكتابة من Actions حيث يكون ذلك مناسباً لسياسات المستودع؛ لا تعطل حماية الفرع إن كنت تحتاجها.
- إذا ظهر خطأ توليد الصورة أو لم تُحدّث، راجع سجل تشغيل Actions. ستظل الصورة السابقة موجودة. يمكن الاعتماد على مخطط GitHub الأصلي إلى أن تحل المشكلة.
- GitHub قد يوقف المهام المجدولة للمستودعات العامة الخاملة بعد فترة؛ أعد تفعيلها من Actions عند الحاجة.

المهمة تستعمل مشروع Platane/snk@v3 (طرف ثالث): https://github.com/Platane/snk
تعتمد الألوان على إعدادات GIF الموثقة في المشروع. الرسم ليس عداداً مباشراً يتغير في كل زيارة.

## 3. ما يتحرك فعلاً؟

| العنصر | طريقة الحركة |
|---|---|
| الاسم والبانر | hero.gif: لمعة تمر على الاسم، مدار ونقاط متحركة ومؤشر نبضي |
| المشاريع | projects.gif: موجة ضوئية تتحرك داخل بطاقات المشاريع |
| المهارات | skills.gif: انتقال إضاءة بنفسجية بين المهارات |
| المساهمات | contributions.gif: ثعبان بنفسجي يتولد من بيانات التقويم عند تشغيل GitHub Actions |
| تفاصيل المشاريع والمهارات | details/summary: يفتحها الزائر بالنقر، وهي مدعومة في Markdown |

جميع صور GIF تُحمّل من المستودع نفسه، ولا تعتمد على خوادم صور إحصائيات خارجية. يمكن أن تتوقف الحركة إذا منعها المتصفح أو إعداداته؛ تبقى الإطارات مقروءة. الزيارة لا تسجل حدثاً أو تغير بيانات المساهمات لحظياً.

GitHub لا يسمح بتنفيذ JavaScript أو CSS مخصص داخل README. لذلك لا يمكن تحويل البطاقات إلى تفاعلات hover حقيقية أو تحريك عناصر HTML حسب المؤشر. البديل المستعمل هو حركة GIF تلقائية، وروابط عادية، وتفاصيل قابلة للفتح. لتفاعل متقدم فعلياً يمكن إنشاء موقع مستقل عبر GitHub Pages وإضافة رابط له من البروفايل.

## 4. تعديل التصميم مستقبلاً

الصور المرفقة مكتملة وجاهزة ولا تحتاج Python لتظهر. لكن يمكنك إعادة توليدها من الملفات المصدرية الموجودة في tools/:

```bash
python -m pip install -r tools/requirements.txt
python tools/generate_artwork.py
```

على Windows يمكنك استخدام `py` بدلاً من `python`.

عدّل قائمة `cards` داخل الدالة `projects()` لتغيير المشاريع، وقائمة `groups` في الدالة `skills()` لتغيير المهارات. حدّث أيضاً نصوص alt وقسم التفاصيل داخل README.md. تتضمن الحزمة الخطوط الحرة المرخصة وفق OFL لتسهيل إعادة التوليد.

لتصدير معاينة ثابتة:

```bash
python tools/generate_artwork.py --preview preview.png
```

هذا الأمر لا يستبدل مساهمات GitHub التي جرى توليدها؛ تظهر في المعاينة رسالة الحالة الأولية فقط. لا تستخدم --reset-contributions إلا إذا أردت إعادة تعيين الملف إلى شاشة الانتظار.

لتقليل الحركة، بدّل المسارات التالية داخل README:
- assets/hero.gif → assets/hero-static.png
- assets/projects.gif → assets/projects-static.png
- assets/skills.gif → assets/skills-static.png

لإيقاف حركة المساهمات، احذف صورة contributions.gif من README أو استبدلها برابط إلى صفحة حسابك.

## 5. ملاحظات التخصيص

اخترنا EyeCare AI وStudyRank وKhutay كمشاريع بارزة بناءً على مشروعاتك المعروفة. لم نفترض أنها جميعاً منشورة في مستودعات عامة؛ لذلك يوجد رابط عام لمستودعاتك، ولا توجد روابط فردية مخترعة. أضف رابط المستودع الصحيح لكل مشروع عندما ترغب، مثلاً ضمن قسم التفاصيل:

`[Project name](https://github.com/Tahleesh/REPOSITORY-NAME)`

الملفات والتصميم تم التحقق منها محلياً، لكن لم يتم تشغيل المهمة على حسابك أو رفع تغييرات إلى المستودع. نتيجة المساهمات الفعلية تظهر بعد أول تشغيل ناجح.

## مراجع

- https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- https://docs.github.com/en/account-and-profile/concepts/personal-profile
- https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
- https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections
- https://github.com/github/markup
- https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- https://github.com/Platane/snk
