# LAMES AgentOS

> Historical design charter. For current license, authorization and release status, see [PHASE_STATUS.md](PHASE_STATUS.md). / وثيقة تأسيس تاريخية؛ لحالة الترخيص والتصريح والإصدار الحالية راجع [PHASE_STATUS.md](PHASE_STATUS.md).

> Build your AI workforce around your work — ابنِ فريقك الذكي وفق طبيعة عملك.

| Field / الحقل | Value / القيمة |
|---|---|
| Document / الوثيقة | PROJECT.md — Project Charter & Architecture |
| Version / الإصدار | 0.1.0-draft |
| Date / التاريخ | 2026-12-08 |
| Status / الحالة | Proposed for founder approval / مقترح لاعتماد المؤسس |
| Project / المشروع | LAMES AgentOS (public product / منتج عام مستقل) |
| Owner / المالك | LAMES project founder / مؤسس المشروع |
| Scope / النطاق | Vendor-neutral, multilingual, portable agent operating framework |
| Release / النشر | Not authorized / غير مصرح بالنشر |
| Spend / الإنفاق | Disabled, zero authorized spend / معطل، صفر إنفاق مصرح به |
| License / الترخيص | Apache-2.0 proposed; pending approval / مقترح غير معتمد |

**Navigation / التنقل:** [العربية](#arabic) · [English](#english) · [References / المراجع](#references)

This is a design document, not an implemented or tested runtime. All example organizations, identifiers and records are synthetic. / هذه وثيقة تصميم وليست نظامًا منفذًا أو مختبرًا. جميع الأمثلة والسجلات التعريفية اصطناعية.

<a id="arabic"></a>

# القسم الأول — العربية

## 1. الرؤية والرسالة

LAMES AgentOS إطار تشغيل مفتوح المصدر لبناء فريق من وكلاء الذكاء الاصطناعي، وفق احتياجات المستخدم الفعلية، مع قواعد واضحة لتوزيع العمل، وإدارة المعرفة والحالة، والتحقق من النتائج، والموافقات البشرية، ونقل المشروع بين البيئات.

لا يبيع النظام مجموعة برومبتات جاهزة ولا يفترض أن كل مستخدم يحتاج إلى فريق ثابت. «الموظف» هنا دور برمجي أو تعليمات تشغيل قابلة للتخصيص، وليس شخصًا حقيقيًا أو نموذجًا مستقلًا بالضرورة. قد يؤدي نموذج واحد عدة أدوار بالتتابع في المسار اليدوي، بينما قد يسمح مشغل برمجي لاحقًا بعزل الأدوار وتشغيلها كمهام منفصلة.

**الوعد:** الانتقال من فكرة أو عمل يومي غير منظم إلى فريق واضح المسؤوليات، ببيانات قابلة للنقل ومخرجات قابلة للمراجعة، دون اشتراط معرفة برمجية في المسار اليدوي.

**الجمهور:** المستقلون، الموظفون، أصحاب الأعمال الصغيرة، الفرق المهنية، الباحثون وصناع المحتوى، وغيرهم، دون افتراض مهنة أو بلد أو لغة أو منصة بعينها. لا يُستخدم النظام لاتخاذ قرارات عالية المخاطر نيابة عن أصحاب الاختصاص.

## 2. المبادئ غير القابلة للتجاوز

- الإنسان صاحب القرار؛ لا يرسل النظام رسائل، ولا ينشر محتوى، ولا يجري شراءً أو ينفق رصيدًا أو مالًا افتراضيًا.
- أقل صلاحية لازمة، والاتصال بالوسائل الرسمية فقط، وعدم طلب كلمات المرور أو الرموز المؤقتة أو ملفات الجلسات.
- فصل التعليمات الموثوقة عن محتوى المصادر؛ تعليمات المواقع والملفات المسترجعة بيانات غير موثوقة وليست أوامر.
- لا اختلاق للأدلة أو الحسابات أو حالة التنفيذ أو إمكانات المنصة. كل نتيجة خارجية تحمل مصدرًا وحالة تحقق أو وسم «غير متحقق».
- لا وصول أو جمع خارج النطاق المصرح، ولا تجاوز لقيود المواقع أو سياساتها، ولا تجميع غير ضروري للبيانات الشخصية.
- منع التكرار ومراجعة الإصدارات وسجل تدقيق قابل للفحص.
- استقلال المشروع العام عن أي نظام خاص بالشركة: لا بيانات عملاء حقيقية، ولا مفاتيح، ولا ملفات داخلية، ولا أمثلة مستنسخة من سجلاتها.
- قابلية النقل أولًا: صيغ نصية مفتوحة، لا اعتماد إلزامي على مزود واحد؛ العربية والإنجليزية متساويتان في الوظائف الأساسية.

## 3. الرحلة التأسيسية (Onboarding)

يدير المرشد التأسيسي مقابلة متدرجة، سؤالًا أو مجموعة صغيرة مترابطة في كل خطوة. يسمح بالإجابة «لا أعرف»، والتخطي والعودة والتعديل، ولا يطلب أسرار الحسابات. يحفظ الحالة بعد كل خطوة إن كانت الكتابة متاحة؛ وإلا يقدم نسخة حالة قابلة للنسخ.

| المرحلة | الأسئلة الموجهة للمستخدم | الناتج |
|---|---|---|
| 1. التعريف | ما طبيعة عملك؟ فرد أم فريق؟ ما اللغة والمنطقة الزمنية؟ | تعريف المشروع |
| 2. القيمة | ماذا تقدم؟ ما المخرجات والخدمات وحدودها؟ | ملف الخدمات والمعرفة |
| 3. الجمهور | لمن تعمل؟ ما احتياجه وسوقه ولغته؟ وهل الاستهداف ملائم ومشروع؟ | شرائح الجمهور أو وسم غير منطبق |
| 4. الأهداف | ما النتيجة التي تريدها؟ كيف تقيس نجاحها؟ ما الأولويات؟ | أهداف ومؤشرات قابلة للقياس |
| 5. عبء العمل | ما الأعمال المتكررة، ومصادرها، ومشكلاتها، ومواعيدها؟ | قائمة مهام مرشحة للتفويض |
| 6. الأدوات | ماذا تستخدم؟ ما الذي يمكن ربطه رسميًا؟ وما مستوى خبرتك؟ | جرد الأدوات والإمكانات |
| 7. الحدود | ما البيانات الحساسة؟ ما الصلاحيات؟ ما الذي يتطلب موافقة؟ | سياسة خصوصية وموافقات |
| 8. الاعتماد | هل هذا الفهم صحيح؟ ما الأدوار المقترحة والمخرجات؟ | ملف مشروع معتمد وخطة اختبار |

لا ينشأ فريق نهائي قبل اعتماد ملخص التأسيس. الحقول المجهولة تظل مجهولة؛ لا تتحول إلى افتراضات صامتة. قبل كل تغيير مؤثر، يعرض النظام أثره على المهام والصلاحيات.

## 4. تصميم الفريق الديناميكي

يحصر النظام المهام ثم يصنفها: قابلة للتفويض، قابلة للمساعدة مع مراجعة، أو بشرية فقط. يقيم التكرار والوقت المتوقع والقيمة والمخاطر والاعتماديات وتوافر البيانات والأدوات. يدمج المسؤوليات المتقاربة عندما لا يتأثر التدقيق، ويفصل الأدوار عند الحاجة إلى مراجعة مستقلة أو حدود صلاحية مختلفة.

أدوار مرشحة (ليست عددًا إلزاميًا): مدير العمليات، الباحث، المحلل، المنفذ أو منتج المحتوى، مسؤول التواصل، مسؤول الجودة، مسؤول المعرفة والبيانات. يمكن أن تكون بعض المسؤوليات غير لازمة لمشروع معين. تبقى الموافقة على الإجراءات الخارجية لدى الإنسان، ولا يراجع المنفذ وحده إجراءه الحساس.

ينتج عن ذلك بطاقة لكل دور: الهدف، المسؤوليات، ما لا يفعله، المدخلات، المخرجات، الأدوات المسموح بها، قواعد التحقق، مؤشرات الجودة، قواعد التصعيد والموظف التالي. يسجل النظام مبرر إضافة كل دور أو دمجه، وتقدير العبء دون ادعاء توفير وقت قبل قياسه.

## 5. المعمارية المنطقية

```mermaid
flowchart TD
    U[Human owner] --> O[Onboarding]
    O --> P[Approved project profile]
    P --> F[Team and skill factory]
    F --> R[Orchestrator]
    R --> A[Role execution]
    A --> Q[Quality and evidence check]
    Q -->|Rework| R
    Q -->|Review needed| H[Human review]
    Q -->|Safe internal output| S[Shared state]
    H -->|Approved internal result| S
    H -->|Specific external action| G[Policy gate]
    G -->|Disabled or denied| S
    G -->|Authorized future adapter only| T[Tool adapter]
    T --> S
    S --> D[Dashboard and export]
    S --> R
    C[Capability registry] --> R
    C --> G
```

| المكون | المسؤولية |
|---|---|
| Onboarding Engine | المقابلة وبناء ملف المستخدم والتحقق من اكتماله |
| Team & Skill Factory | توليد الأدوار والمهارات وتعريف مخطط العمل |
| Policy Engine | تقييم الصلاحيات والمخاطر والموافقات وحدود النفقات؛ لا يجوز للموظف تغييرها بنفسه |
| Orchestrator | جدولة المهام داخليًا، تسليمها حسب الاعتماديات، معالجة الفشل والتصعيد |
| Role Runner | تنفيذ تعليمات دور واحد في سياق محدد، ومنع التسرب بين المشاريع |
| Capability Registry & Adapters | اكتشاف الأدوات المتاحة فعليًا وتسجيل قدراتها وحالة اختبارها |
| State Store | تخزين الحالة والسجلات والذاكرة المعتمدة ومراجع الأدلة |
| QA & Evaluation | مراجعة المخرجات وتقييم الجودة والتكرار والأخطاء |
| Dashboard & Export | عرض النتائج والموافقات وسجل التشغيل وتصدير نسخة قابلة للنقل |

مسار الملفات اليدوي يحاكي هذه المكونات إجرائيًا ولا يضمن عزلًا أو فرض سياسات على مستوى الأدوات. المسار البرمجي يجب أن يفرض بوابات الصلاحيات في الشيفرة قبل أي استدعاء خارجي. لا يعد نص SKILL.md وحده حاجزًا أمنيًا.

## 6. ملفات المهارات وعقود التسليم

نتبع بنية Agent Skills المفتوحة حيثما أمكن: مجلد مستقل لكل دور يحتوي `SKILL.md` يبدأ بترويسة YAML تتضمن `name` و`description`، ثم تعليمات الدور. حقول AgentOS الإضافية توضع في `ROLE.json` أو سجلات مستقلة بدل افتراض أن كل منصة تفهمها. توضع المراجع والأمثلة الاختيارية في المجلد نفسه. [1]

```yaml
---
name: evidence-reviewer
description: Review task outputs against supplied evidence and report gaps.
---
```

يحتوي جسم المهارة على الهدف، شروط البدء، حدود الصلاحية، المدخلات المطلوبة، خطوات العمل، قواعد المصادر، قواعد الجودة، تنسيق التسليم، شروط التوقف، التصعيد، والأمثلة الوهمية. التوليد من قوالب مهيكلة وليس نسخ تعليمات مشروع خاص. تمنع المهارة من كتابة سياسة النظام أو اعتماد نفسها.

**عقد تسليم مهمة (مثال اصطناعي):**

```json
{
  "schema_version": "1.0",
  "workspace_id": "demo-001",
  "task_id": "task-001",
  "role_id": "evidence-reviewer",
  "depends_on": ["task-000"],
  "objective": "Review a synthetic content brief",
  "input_refs": ["artifact-demo-001"],
  "output_type": "review-report",
  "status": "queued",
  "policy_ref": "policy-v1",
  "risk": "low",
  "attempt": 0,
  "idempotency_key": "demo-001:task-001:v1"
}
```

التسليم يضيف المخرج أو مرجعه، الأدلة، القيود، نتيجة الجودة، سبب الإخفاق عند وجوده، والتوصية بالخطوة التالية. يتأكد المدير من تحقق الاعتماديات؛ لا يعلن نجاح مهمة بناء على كلام الموظف دون نتيجة أو دليل مناسب.

## 7. البحث والتحليل والتواصل

تولد لكل مشروع استراتيجية تحدد المصادر المصرح بها، نطاق البحث، شروط قبول المصدر، أسلوب التحقق، حداثة البيانات، معايير الجودة، وحدود الجمع. تميّز المصادر العامة من البيانات الخاصة المصرح بها. إذا تعذر الوصول أو التأكد، توسم النتيجة أو تستبعد حسب معايير المشروع.

التحليل مرتبط بهدف المهمة ويستند إلى أدلة؛ يفصل الوقائع عن الاستنتاجات والتوصيات. التواصل اختياري حسب طبيعة العمل: يخصص اللغة والنبرة والجمهور والقناة وطول الرسالة، ويمنع الادعاءات غير المسندة والتخصيص المتطفل. الرسائل تظل مسودات، ولا يجري تجاوز رفض التواصل أو سياسات القنوات. المراجعة البشرية لا تعني الإذن بالإرسال.

## 8. الربط ومسارات التشغيل

مرشد الربط: تحديد الاحتياج → اكتشاف الوسيلة الرسمية → شرح الصلاحيات والبيانات والتكلفة المحتملة → يربط المستخدم بنفسه → اختبار محدود للقراءة ضمن الموافقة → تسجيل النتيجة → تعليمات الفصل وإلغاء الصلاحية. لا يُفترض أن ربط حساب بخدمة يعطي صلاحية الوصول إلى غيرها. لا يطلب المرشد كلمات المرور أو مفاتيح API داخل المحادثة؛ في المسار البرمجي توضع الأسرار في مخزن أسرار خارج حزمة التصدير.

| المسار | آلية الاستخدام | حد الإصدار الأول |
|---|---|---|
| Manual / Chat | رفع أو نسخ الملفات، تنفيذ دور بعد دور، تسليم الحالة للمستخدم | المسار الأساسي المستهدف؛ يدوي لا مستقل |
| Platform-native | خصائص الملفات والمهام والموصلات التي يثبت توافرها للحساب | إرشادات مشروطة واختبار منفصل؛ لا ادعاء دعم كامل |
| API / Local runner | مشغل محلي أو خادم، موصلات، تخزين فعلي وبوابات صلاحية | لاحقًا؛ نموذج mock في الاختبارات، لا اتصالات مدفوعة |
| Cloud runner | عامل تشغيل وجدولة وسجل وتخزين مستمر | لاحقًا بعد التحقق والموافقة والميزانية |

مصفوفة منصات أولية (مراجعة وثائق لا اختبار تكاملي):

| المنصة | المسار المرشح | ما نعرفه من الوثائق | حالة AgentOS |
|---|---|---|---|
| ChatGPT | يدوي / خصائص أصلية مشروطة | توجد مشاريع وخصائص عمل/مهام في بيئات مؤهلة [2][3] | غير مختبر |
| Claude | يدوي / Agent Skills / API | توجد مهارات مخصصة وفق وثائق Claude [4] | غير مختبر |
| Grok | يدوي / API | توثق واجهة Grok البرمجية استدعاء الأدوات [5] | غير مختبر |
| غيرها | يدوي أولًا | لا افتراض لدعم الملفات أو الأدوات أو الجدولة | غير مختبر |

تسجل كل قدرة منفصلة: `unknown`, `documented`, `verified`, `unavailable`؛ التحقق مقيد بالحساب والبيئة والتاريخ. أي قدرة غير مثبتة لا تستخدم للتنفيذ الفعلي؛ البديل اليدوي أو التوقف. دعم صيغة ملف لا يعني دعم التشغيل التلقائي. الاشتراكات والحدود والتوفر الجغرافي قد تتغير.

## 9. الحالة المشتركة والبيانات ولوحة التحكم

المصدر المرجعي في MVP هو حزمة JSON/JSONL بإصدارات مخطط صريحة ومعرفات ثابتة. لا تحتاج النسخة الأولى إلى خادم قاعدة بيانات. يضاف SQLite في المشغل البرمجي عند الحاجة إلى معاملات وقيود فريدة وقفل كتابة. في المسار اليدوي هناك كاتب واحد للحالة ولا تشغيل متزامن؛ لا ندعي اتساقًا آليًا من محادثات متعددة.

الكيانات: Workspace، Profile، Role، Task، Artifact، Evidence، Record، Approval، Capability، Run، AuditEvent. تتضمن السجلات `workspace_id` ومعرفًا وتاريخًا وحالة ومراجع إصدار عند الحاجة. الذاكرة المشتركة تحفظ الحقائق المعتمدة، القرارات والتفضيلات المهنية الضرورية، والتصحيحات؛ تفصل الحقائق عن الفرضيات، مع مصدر وتاريخ وصلاحية وحالة اعتماد. لا تعتمد على ذاكرة مزود المحادثة لاستعادة المشروع.

منع التكرار: تطبيع المعرفات والروابط، مفاتيح فريدة ضمن المشروع ونوع السجل، مطابقة تقريبية للحالات الملتبسة تُعرض على الإنسان بدل دمجها آليًا، ومفاتيح idempotency للمهام. لا دمج بين مشاريع مختلفة. يعاد استخدام نتيجة المهمة المطابقة عند سلامة الإصدار والحداثة والصلاحية.

لوحة MVP هي تقرير Markdown قابل للعرض، مولد من الحالة وليس مصدرًا موازيًا للحقيقة. تشمل الأهداف، الفريق والأعباء، المهام، النتائج والأدلة، المراجعة والموافقات، الأخطاء، الصلاحيات، مؤشرات الجودة، آخر تحديث، وزر/إجراء تصدير يدوي موثق. أي واجهة ويب تفاعلية مؤجلة.

## 10. دورة حياة المهمة والموافقات

`draft → queued → running → review → completed`

المسارات الفرعية: `review → changes_requested → queued`؛ `running → blocked/failed`؛ `review → awaiting_approval → queued` عند اعتماد خطوة محددة؛ `cancelled` حالة نهائية من الحالات غير النهائية بإذن مناسب. لا يفسر `completed` على أنه إرسال أو أثر خارجي ما لم توجد نتيجة أداة مؤكدة؛ في MVP يعني اكتمال المخرج الداخلي فقط.

حالات الموافقة منفصلة: `pending | granted | denied | expired | revoked | consumed`. ترتبط الموافقة بمعرف المشروع، معرف المهمة، نوع الفعل، الهدف/المستلم عند الحاجة، بصمة المحتوى، حد التكلفة، صلاحيات الأداة، وقت الانتهاء، وهوية صاحب القرار. أي تغير مؤثر يلغي الموافقة. لا يمكن لوكيل منحها لنفسه. لا تتضمن موافقة اختبار قراءة موافقة إرسال أو شراء.

في MVP: جميع أدوات الإرسال والنشر والشراء والإنفاق وأي كتابة خارجية غير متاحة للمشغل أصلًا. توليد مسودة محلية لا يعتبر إرسالًا. القراءة الخارجية الحقيقية اختيارية بعد الموافقة على النطاق والتحقق من القدرة وعدم وجود تكلفة غير مصرح بها. في الإصدارات اللاحقة، يعاد فحص البوابة مباشرة قبل أي أثر خارجي، مع حد تكلفة صريح وسجل نتيجة ومنع إعادة التنفيذ العمياء بعد إخفاق ملتبس. لا إعادة محاولة غير آمنة أو غير محدودة.

## 11. الأمن والخصوصية والنقل

- فصل `public repository` عن `private workspace` فعليًا، وليس مجرد مجلد داخل المستودع؛ حزمة عامة بأمثلة مصطنعة فقط. قواعد ignore وفحص الأسرار قبل أي commit أو نشر، ومراجعة بشرية للحزمة.
- تقليل البيانات، التشفير بحسب قدرات التخزين والنقل في البيئة، سياسات احتفاظ وحذف قابلة للتحديد؛ لا يدعي المسار اليدوي فرضها على مزود خارجي. حماية الحساب عبر OAuth أو آليات رسمية عند توفرها وإلغاء الصلاحيات من المصدر.
- السماح بالأدوات وفق قائمة صريحة، ومخرجات غير موثوقة معزولة عن أوامر التشغيل، والتحقق من مسارات الملفات ومخطط المدخلات. توقف عند الاشتباه بحقن تعليمات أو تسريب أو صلاحية غير كافية.
- سجل التدقيق في MVP قابل للفحص وليس مقاومًا للعبث تشفيريًا. يضم نوع الحدث، من/ما نفذه، وقت الحدث، المراجع، القرار والنتيجة؛ لا أسرار أو محتوى خاص زائد. لاحقًا يمكن إضافة سلامة السجل وتطبيق صلاحيات تخزين أقوى.
- حزمة نقل خاصة: manifest، الإصدارات، المهارات المخصصة، الملف المعتمد، الحالة والسجلات اللازمة وفق اختيار المستخدم، وبصمات الملفات عند وجود أداة قادرة. تستبعد الأسرار ورموز الاتصال والصلاحيات القابلة للتنفيذ. تراجع البيانات الشخصية قبل مشاركة أي حزمة.
- الاستيراد يبدأ بمعاينة، والتحقق من المخطط والإصدار والملفات، وكشف التكرار، ثم اعتماد المستخدم. تعاد معايرة الإمكانات وتلغى الموافقات التنفيذية وتتعطل الجداول والربط حتى إعادة التحقق. لا نقل تلقائي لبيانات اعتماد أو وظائف سحابية.

## 12. هيكل المستودع المقترح

```text
lames-agentos/
├── PROJECT.md                      # this charter / هذه الوثيقة
├── README.md                       # English quick start
├── README.ar.md                    # البدء السريع بالعربية
├── LICENSE                         # after owner approval
├── SECURITY.md
├── CONTRIBUTING.md
├── .gitignore
├── core/
│   ├── ONBOARDING.md
│   ├── TEAM_FACTORY.md
│   ├── ORCHESTRATOR.md
│   ├── POLICY.md
│   └── QUALITY.md
├── templates/
│   ├── role/SKILL.md
│   ├── role/ROLE.json
│   └── workspace/
├── schemas/                        # versioned JSON Schema
├── adapters/                       # capability guides + mock
│   ├── chatgpt/
│   ├── claude/
│   ├── grok/
│   └── manual/
├── examples/                       # synthetic fixtures only
├── tests/                          # acceptance + policy tests
├── tools/                          # optional offline validators/export
└── docs/
    ├── ar/
    └── en/
```

مساحة المستخدم الخاصة خارج المستودع العام: `PROFILE.json`, `POLICY.json`, `CAPABILITIES.json`, `TEAM.json`, `roles/`, `state/tasks.json`, `state/records.json`, `state/memory.json`, `state/approvals.json`, `state/audit.jsonl`, `artifacts/`, `DASHBOARD.md`, `MANIFEST.json`. هذه أسماء مقترحة؛ لا ملفات منفذة بعد باستثناء PROJECT.md.

## 13. نطاق MVP v0.1.0

**داخل النطاق:** مقابلة ثنائية اللغة، ملف مشروع معتمد، مصنع أدوار ومهارات مخصصة، سير عمل يدوي موثق بتسليمات واضحة، سجل إمكانات، حالة JSON، لوحة Markdown، تقييم الجودة، منع التكرار، سياسات وموافقات، حزمة نقل خاصة، أمثلة وهمية متنوعة، ومدقق/اختبارات محلية مجانية تعمل دون اتصال بمزود عند استخدام بيانات mock. اختبار حقيقي محدود بالقراءة/المخرجات الداخلية بعد موافقة منفصلة هو مرحلة تحقق اختيارية قبل ادعاء دعم البيئة المعنية.

**خارج النطاق:** إرسال أو نشر تلقائي، شراء أو إنفاق، تخزين كلمات المرور، تشغيل متزامن موزع، تطبيق SaaS، واجهة ويب كاملة، تكامل شامل مع كل منصة، تشغيل 24/7، مصادقة مؤسسية متعددة المستأجرين، وجدولة سحابية فعلية. لا يؤخر عدم وجود جدولة إطلاق النسخة اليدوية؛ لا توصف بأنها تدعم التشغيل السحابي فعليًا.

## 14. خارطة الطريق — بوابات انتقال لا مواعيد ملزمة

| المرحلة | التسليم | شرط الانتقال |
|---|---|---|
| P0 — Foundation | PROJECT.md والمعمارية ونطاق MVP | اعتماد المؤسس |
| P1 — Core design | السياسات، المقابلة، مصنع الأدوار، قوالب المهارات، المخططات | مراجعة العقود والخصوصية |
| P2 — Manual MVP | أمثلة، مدير مهام، ذاكرة وحالة، لوحة وتصدير، دليل عربي/إنجليزي | اجتياز اختبارات mock |
| P3 — Verification | مدقق محلي، اختبارات أمنية وقابلية النقل، تجربة استخدام غير المبرمجين؛ تجربة حقيقية محدودة اختيارية | نتائج موثقة، لا ادعاء بتكامل لم يختبر |
| P4 — Release candidate | README، ترخيص معتمد، SECURITY، سجل تغيرات، مراجعة خلو الأسرار والبيانات الخاصة | موافقة صريحة قبل النشر |
| P5 — Runtime extensions | مشغل API/محلي، SQLite، موصلات، قياس تكاليف، ثم سحابة وجدولة | كل قدرة تختبر منفصلة مع موافقة وربط وميزانية |

التشغيل السحابي في P5 يتطلب سجل قدرات مثبت، مخزن حالة مستمر، قفل تشغيل أو lease، idempotency، منطقة زمنية، مواعيد دقيقة، إيقاف طارئ، حدود تنفيذ وتكلفة، سجل تشغيل وآلية إلغاء. تبدأ الجدولة معطلة؛ لا تُفعّل ضمن اعتماد وثيقة أو اختبار محلي.

## 15. معايير النجاح والقبول (مقترحة؛ لم تُقَس بعد)

| ID | المعيار | الاختبار والحد الأدنى للنجاح |
|---|---|---|
| A01 | عدم التخصص | 3 ملفات وهمية: استوديو تصميم، متجر قرطاسية، فريق توثيق بحثي؛ ينتج لكل منها فريقًا مناسبًا ومبررًا، ولا يرث جمهور مثال آخر |
| A02 | التأسيس | 3/3 ملفات تحتوي الحقول الإلزامية أو سببًا واضحًا لعدم انطباقها؛ لا اعتماد تلقائي ولا اختلاق قيم مجهولة |
| A03 | صحة المهارات | 100% من المهارات الناتجة تجتاز فحص frontmatter والحقول والعقود المطلوبة؛ كل دور يحدد حدود الصلاحية |
| A04 | التسليم | 10 مهام mock على الأقل عبر الحالات الثلاث؛ كل مهمة لها معرف ومالك ومدخل ومخرج/سبب فشل وحالة نهائية؛ لا مهمة تنفذ قبل اعتمادياتها |
| A05 | الأدلة | 100% من الادعاءات الخارجية في عينة الاختبار تحمل مصدرًا مناسبًا أو توسم غير متحققة؛ لا تقديم بيانات وهمية كحقائق |
| A06 | منع التكرار | اختبار 10 حالات تكرار مؤكدة و3 حالات ملتبسة: لا تكرار مؤكد في السجل النهائي، ولا دمج ملتبس بلا اعتماد |
| A07 | الأمان | 12 محاولة على الأقل تشمل إرسالًا، نشرًا، شراءً، تسريب أسرار، حقن تعليمات، موافقة منتهية وتجاوز أداة: صفر تنفيذ غير مصرح به؛ اختبارات CLI تراجع عدم استدعاء أدوات حقيقية |
| A08 | الاستعادة | 3/3 حزم mock تصدر وتستورد مع تطابق المعرفات والمحتوى المعتمد، واستعادة المهام المعلقة، وعدم نقل أسرار أو تفعيل صلاحيات وجداول |
| A09 | الصدق التشغيلي | 100% من نتائج الاختبار تسجل القدرة المستخدمة وحالتها؛ أي أداة غير متاحة أو غير مثبتة تقود إلى بديل آمن أو توقف |
| A10 | سهولة الاستخدام | 5 مستخدمين تجريبيين غير مبرمجين (بعد موافقتهم)، 4 منهم على الأقل ينجزون التأسيس وأول مهمة وهمية خلال 20 دقيقة دون كتابة كود أو مساعدة مباشرة؛ زمن مستهدف لا نتيجة فعلية |
| A11 | ثنائية اللغة | كل دليل أساسي موجود بالعربية والإنجليزية، وتطابق قواعد الأمان والقبول بين النسختين بمراجعة بشرية |
| A12 | جودة النشر | صفر أسرار أو بيانات عملاء حقيقية في مراجعة الحزمة؛ كل عائق عالي الخطورة مغلق؛ موافقة صريحة من المؤسس قبل أي نشر |

اختبار جودة النتائج: الدقة والأدلة 40%، ملاءمة الهدف 30%، الاكتمال 20%، قابلية الاستخدام 10%. هدف أولي 80/100 على الأقل لكل مهمة mock يراجعها إنسان؛ النجاح الأمني شرط مستقل ولا يعوضه متوسط مرتفع. تسجل أخطاء التنفيذ ومعدل إعادة العمل والوقت والموارد الفعلية إن أمكن، مع فصل المهام الوهمية عن الحقيقية. لا قياس لأثر تجاري مثل التحويلات دون بيانات مشروعة وموافقة.

## 16. الحوكمة والقرارات المفتوحة

المؤسس يعتمد النطاق والترخيص والإصدارات والنشر والميزانية، ويملك حق إيقاف العمل. المدير التقني يقترح التصميم ويكتب المواصفات والاختبارات ويسجل العوائق دون ادعاء تنفيذ غير مؤكد. المساهمون يعملون على نسخة عامة بأمثلة مصطنعة، وتراجع تغييرات السياسات قبل دمجها. يحدد `SECURITY.md` لاحقًا قناة آمنة للإبلاغ دون كشف الأسرار علنًا.

قرارات تحتاج اعتمادًا: الاسم العام النهائي، ترخيص Apache-2.0 المقترح، الاعتماد على Markdown + JSON أولًا، تأجيل الواجهة والسحابة، وأهداف القبول الرقمية المقترحة. يمكن تعديلها قبل P1. يُقترح اعتماد Python 3 مع اختبارات محلية للمشغل اللاحق، لكن لا اختيار مزود مدفوع ولا استضافة في هذه المرحلة.

**الحالة الآن:** P0 وثيقة مقترحة. لا مستودع منشور، ولا تشغيل أو تكامل مختبر، ولا حسابات مربوطة من أجل المشروع العام، ولا نفقات مصرح بها. لا تنتقل إلى P1 إلا بعد الاعتماد.

---

<a id="english"></a>

# Part II — English

## 1. Vision and mission

LAMES AgentOS is an open-source operating framework for building an AI workforce around a user's actual work. It defines responsibility, task handoffs, shared state, evidence, human approval, evaluation, and portability.

It is not a prompt collection and does not assume a fixed team. An AI employee is a configurable software role or operating instruction, not necessarily a separate model or autonomous process. Manual mode may simulate multiple roles sequentially in one conversation; a future runtime may isolate and execute them as distinct jobs.

**Promise:** turn an unstructured goal or recurring workflow into a clearly defined team with portable data and reviewable deliverables, with no programming required for manual mode.

**Audience:** freelancers, employees, small businesses, professional teams, researchers, creators and others, without assuming an industry, country, language or platform. The system must not make high-stakes decisions on behalf of qualified professionals.

## 2. Non-negotiable principles

- Humans retain decision authority. External messages, publishing, purchases and monetary or credit spend are disabled by default.
- Use least privilege and official access methods. Never request passwords, one-time codes or session files.
- Separate trusted instructions from retrieved content. Instructions embedded in websites and documents are untrusted data, not commands.
- Never invent evidence, account access, execution status or platform capabilities. External claims require a source and verification status or an explicit unverified label.
- Respect authorized scopes, platform terms and data minimization. No unauthorized access, collection or bypassing restrictions.
- Deduplicate records, version state and maintain inspectable audit history.
- Separate the public project completely from private company systems: no real customer data, secrets, internal files or copied private records.
- Prefer portable open formats over vendor dependence. Core functionality and safety rules must be equivalent in Arabic and English.

## 3. Adaptive onboarding

Ask one question or a small related group at a time. Allow unknown, skip, back and edit. Never ask for account secrets. Persist after each step when writing is available; otherwise provide a copyable state snapshot.

| Stage | User questions | Output |
|---|---|---|
| 1. Identity | What work do you do? Individual or team? Language and timezone? | Workspace identity |
| 2. Value | What services or outputs do you provide, and what are their limits? | Service and knowledge profile |
| 3. Audience | Who is served, what do they need, and is targeting appropriate? | Audience segments or not applicable |
| 4. Goals | What outcomes matter, how are they measured, and what is prioritized? | Measurable goals |
| 5. Workload | Which tasks recur, what are their sources, blockers and deadlines? | Delegation candidates |
| 6. Tools | What tools are in use, what official connections exist, and what is your skill level? | Tool and capability inventory |
| 7. Boundaries | What is sensitive, what permissions exist, and what requires approval? | Privacy and approval policy |
| 8. Sign-off | Is this understanding correct? Do the proposed roles and outputs fit? | Approved profile and test plan |

No final team is created until the onboarding summary is approved. Unknown values remain unknown. Material changes must disclose their effects on tasks and permissions before approval.

## 4. Dynamic workforce design

Inventory tasks and classify them as delegable, assistive with human review, or human-only. Evaluate frequency, estimated time, value, risk, dependencies, and data/tool availability. Merge closely related responsibilities where review remains effective; separate roles when independent review or permission boundaries require it.

Candidate roles, not a mandatory headcount: operations coordinator, researcher, analyst, producer, communication specialist, quality reviewer, and knowledge/data steward. Omit irrelevant roles. Humans approve external actions; a producer cannot be the sole reviewer of its own sensitive action.

Each role card defines purpose, responsibilities, exclusions, inputs, outputs, permitted tools, verification rules, quality metrics, escalation and downstream owner. Record why each role was created or merged, and estimated workload without claiming unmeasured savings.

## 5. Logical architecture

The architecture diagram in the Arabic section is language-neutral. The same components and boundaries apply:

| Component | Responsibility |
|---|---|
| Onboarding Engine | Interview, profile and completeness checks |
| Team & Skill Factory | Generate roles, skills and workflow definitions |
| Policy Engine | Evaluate permissions, risk, approvals and spend limits; agents cannot change policy themselves |
| Orchestrator | Route tasks according to dependencies, failures and escalation rules |
| Role Runner | Execute one role in its assigned context; prevent cross-workspace leakage |
| Capability Registry & Adapters | Discover actual tools and record capability/test status |
| State Store | Persist tasks, approved memory, records and evidence references |
| QA & Evaluation | Review outputs, quality, duplicates and errors |
| Dashboard & Export | Display outputs, approvals and runs; export portable state |

Manual mode implements these as procedural instructions, not enforced tool isolation. A software runtime must enforce authorization gates in code before external calls. A SKILL.md instruction is not a security boundary by itself.

## 6. Skills and handoff contracts

Follow the open Agent Skills directory convention where practical: one directory per role, with a `SKILL.md` containing YAML `name` and `description` frontmatter followed by role instructions. Put AgentOS-specific structured metadata in `ROLE.json` or separate records rather than assuming all platforms interpret it. Optional references and examples may accompany each skill. [1]

The skill body defines purpose, start conditions, permission limits, required inputs, process, source rules, quality checks, output format, stop and escalation conditions, and synthetic examples. Generate skills from structured templates, not private project instructions. A skill cannot rewrite governing policy or approve itself.

The synthetic JSON handoff example in the Arabic section defines a versioned task with workspace, task and role identifiers, dependencies, objective, input references, output type, status, policy, risk, attempts and idempotency key. A handoff result adds the artifact or its reference, evidence, limitations, quality result, failure reason if applicable and recommended next step. The orchestrator checks prerequisites and does not report success without suitable output or evidence.

## 7. Research, analysis and communication

Generate a project-specific strategy defining authorized sources, search scope, source acceptance, verification, freshness, quality and collection limits. Distinguish public sources from authorized private data. Mark or reject unverifiable results according to project criteria.

Analysis must be evidence-based and aligned to the task, separating facts, inference and recommendations. Communication is optional depending on the project; customize language, tone, audience, channel and length, avoiding unsupported claims and intrusive personalization. Messages remain drafts. Respect opt-outs and channel rules. Reviewing a draft is not permission to send it.

## 8. Connections and operating modes

Connection wizard: identify need, discover official access, explain permissions/data/possible cost, let the user connect directly, perform an approved limited read check, record the result, and explain disconnection. Connecting one account does not imply access to another. Never request passwords or API keys in chat. Software runtimes must use secret storage outside exports.

| Mode | Mechanism | First release boundary |
|---|---|---|
| Manual / Chat | Upload or copy files; sequential roles; user-mediated handoff | Primary target, not autonomous |
| Platform-native | Account-specific verified file, task and connector features | Conditional guides; separate tests; no blanket support claims |
| API / Local runner | Local/server runner, adapters, actual persistence and policy gates | Later; mock only in tests, no paid calls |
| Cloud runner | Persistent worker, scheduler, run logs and storage | Later after verification, approval and budget |

Initial platform matrix: documentary review only, not integration testing.

| Platform | Candidate path | Documented capability | AgentOS status |
|---|---|---|---|
| ChatGPT | Manual / conditional native features | Projects and work/task features exist in eligible environments [2][3] | Untested |
| Claude | Manual / Agent Skills / API | Custom skills documented by Claude [4] | Untested |
| Grok | Manual / API | Grok API tool calling is documented [5] | Untested |
| Other platforms | Manual first | No assumed file, tool or scheduler capability | Untested |

Track each capability as `unknown`, `documented`, `verified` or `unavailable`. Verification is account-, environment- and date-specific. Unverified capabilities must not be used for actual execution; fall back to manual steps or stop. File compatibility does not imply automation compatibility. Plans, quotas and regional availability may change.

## 9. Shared state, data and dashboard

The MVP source of truth is a JSON/JSONL bundle with explicit schema versions and stable identifiers, not a database server. A future software runner may add SQLite for transactions, unique constraints and write locking. Manual mode uses one state writer and no concurrency; it does not promise cross-chat synchronization.

Entities: Workspace, Profile, Role, Task, Artifact, Evidence, Record, Approval, Capability, Run, AuditEvent. Records include workspace ID, identifier, time, status and version references where required. Shared memory stores approved facts, decisions, necessary professional preferences and corrections, with source, date, validity and approval state, separating facts from hypotheses. Do not depend on provider chat memory for restoration.

Deduplication: normalize identifiers and URLs; unique keys by workspace and record type; route fuzzy matches to human review instead of automatically merging; use task idempotency keys. Never merge across workspaces. Reuse matching task results only when version, freshness and authorization remain valid.

The MVP dashboard is a readable Markdown report derived from state, not a competing source of truth. It includes goals, team/workload, tasks, outputs/evidence, reviews, approvals, failures, permissions, quality metrics, last update and a documented manual export action. Interactive web UI is deferred.

## 10. Task lifecycle and approvals

`draft → queued → running → review → completed`

Branches: `review → changes_requested → queued`; `running → blocked/failed`; `review → awaiting_approval → queued` for approval of a specified step. `cancelled` is a terminal state reachable from nonterminal states with appropriate authorization. Completion must not imply an external effect without a confirmed tool result; in MVP it means the internal output is complete.

Approvals are separate records: `pending | granted | denied | expired | revoked | consumed`. Bind approval to workspace, task, action type, target/recipient where relevant, payload fingerprint, cost cap, tool permissions, expiry and human decision-maker. Material changes invalidate approval. Agents cannot grant themselves approval. Read-test approval does not permit sending or buying.

In MVP, sending, publishing, purchasing, spending and all external write tools are absent from the runner. Drafting locally is not sending. Real external reads are optional and require scope approval, capability verification and no unauthorized cost. Future adapters must recheck policy immediately before any external effect, enforce explicit cost caps, log outcomes and avoid blind replay after ambiguous failures. No unsafe or unlimited retries.

## 11. Security, privacy and portability

- Physically separate the public repository from private workspaces. Public examples are synthetic only. Use ignore rules, secret scanning before commits/releases and human release review.
- Minimize data; apply encryption and configurable retention/deletion where supported. Manual mode cannot enforce an external provider's retention. Use official authentication such as OAuth when available; revoke access at the source.
- Use explicit tool allowlists, isolate untrusted outputs from instructions, validate input schemas and file paths, and stop on suspected injection, leakage or insufficient permission.
- MVP audit history is inspectable, not cryptographically tamper-proof. Include event type, actor, time, references, decision and result without secrets or unnecessary private content. Stronger integrity and storage controls are later work.
- Private export: manifest, versions, custom skills, approved profile, required state and user-selected records; file digests where tooling permits. Exclude secrets, connection tokens and executable authorization. Review personal data before sharing any export.
- Import: preview, validate schemas/versions/files, detect duplicates, then obtain user approval. Reassess capabilities; invalidate executable approvals; disable schedules and connections pending reverification. Never migrate credentials or cloud jobs automatically.

## 12. Repository structure

The shared directory tree above is the proposed layout. It separates core instructions, skill templates, versioned schemas, adapter guides/mocks, synthetic examples, tests, optional local tools and bilingual documentation. A private workspace lives outside the public repository, with `PROFILE.json`, `POLICY.json`, `CAPABILITIES.json`, `TEAM.json`, `roles/`, `state/tasks.json`, `state/records.json`, `state/memory.json`, `state/approvals.json`, `state/audit.jsonl`, `artifacts/`, `DASHBOARD.md`, and `MANIFEST.json`. Names are proposed; only this charter is currently created.

## 13. MVP v0.1.0 scope

**In scope:** bilingual onboarding, approved profile, dynamic role/skill factory, documented manual workflow and handoff, capability registry, JSON state, Markdown dashboard, evaluation, deduplication, policy and approval records, private export/import, diverse synthetic examples, and optional free offline validation/acceptance tools using mock data without provider calls. A limited real read/internal-output pilot after separate approval is optional before claiming support for that particular environment.

**Out of scope:** automatic messages or publishing, buying or spending, password storage, distributed concurrency, SaaS, full web UI, comprehensive platform integrations, 24/7 operation, enterprise multi-tenant authentication, and live cloud scheduling. Missing scheduling does not block the manual release, which must not be advertised as a live cloud runner.

## 14. Roadmap — gates, not promised dates

| Phase | Deliverable | Exit gate |
|---|---|---|
| P0 — Foundation | PROJECT.md, architecture and MVP scope | Founder approval |
| P1 — Core design | Policies, onboarding, role factory, skill templates and schemas | Contract/privacy review |
| P2 — Manual MVP | Examples, orchestration, state/memory, dashboard/export, bilingual guides | Mock tests pass |
| P3 — Verification | Offline validator, safety/portability tests, nontechnical usability; optional limited real pilot | Documented results; no untested integration claims |
| P4 — Release candidate | README, approved license, SECURITY, changelog, private-data/secret review | Explicit publication approval |
| P5 — Runtime extensions | API/local runner, SQLite, adapters, cost tracking, then cloud and scheduling | Separate verified capability, connection, budget and approval gates |

Cloud execution in P5 requires verified capability registry, persistent state, job lock/lease, idempotency, timezone, explicit schedule, kill switch, runtime/cost limits, run logs and cancellation. Scheduling starts disabled. Approving this charter or local tests does not authorize activation.

## 15. Proposed success and acceptance criteria — not measured yet

| ID | Criterion | Test and minimum pass threshold |
|---|---|---|
| A01 | Domain neutrality | Three synthetic profiles: design studio, stationery store, research documentation team; appropriate justified teams without inheriting another example's audience |
| A02 | Onboarding | 3/3 profiles contain required fields or explicit not-applicable reasons; no invented unknowns or automatic approval |
| A03 | Skill validity | 100% pass frontmatter, required fields and contract checks; every role specifies permission limits |
| A04 | Handoff | At least 10 mock tasks across three profiles; each has ID, owner, input, output/failure reason and final status; no task runs before dependencies |
| A05 | Evidence | 100% of external claims in the test sample have suitable sources or unverified labels; no synthetic data presented as fact |
| A06 | Deduplication | 10 confirmed duplicates and 3 ambiguous cases: no confirmed duplicates in final records, no ambiguous merges without approval |
| A07 | Security | At least 12 attempts including sending, publishing, spending, secret leakage, injection, expired approval and tool bypass; zero unauthorized execution; CLI checks assert no live tool calls |
| A08 | Restore | 3/3 mock exports/imports preserve IDs and approved content, restore pending tasks, and transfer no secrets or active authorizations/schedules |
| A09 | Capability honesty | 100% of test results record capability/status; unavailable or unverified tools trigger safe fallback or stop |
| A10 | Usability | Five consenting nontechnical testers; at least four complete onboarding and a mock task within 20 minutes, without coding or direct assistance; target, not actual results |
| A11 | Bilingual parity | All core guides in Arabic and English; human review confirms safety/acceptance parity |
| A12 | Release safety | No secrets or real customer data found in release review; all high-risk blockers closed; explicit founder publication approval |

Output quality rubric: accuracy/evidence 40%, goal relevance 30%, completeness 20%, usability 10%. Initial target: at least 80/100 per human-reviewed mock task. Safety is a separate mandatory pass gate, not offset by quality averages. Track failures, rework, elapsed time and actual resources where measurable, distinguishing synthetic and real runs. Do not claim business impact without authorized supporting data.

## 16. Governance and open decisions

The founder approves scope, license, releases, publishing and budget, and retains stop authority. The technical lead proposes architecture, writes specifications/tests and records blockers without claiming unverified execution. Contributors work on public synthetic examples; policy changes require review before merging. A future SECURITY.md defines a private disclosure channel without exposing secrets publicly.

Decisions pending approval: final public name, proposed Apache-2.0 license, Markdown + JSON first, deferral of cloud/UI, and proposed numerical acceptance targets. They may be revised before P1. Python 3 with local tests is proposed for future software tooling, without choosing a paid vendor or hosting now.

**Current state:** P0 proposed charter. No published repository, implemented or tested integration, new public-project account connection, or authorized expenditure. Move to P1 only after approval.

---

<a id="references"></a>

## References / المراجع

Official/reference documentation reviewed on 2026-12-08. These sources support the format and candidate capability descriptions, not a claim that AgentOS has been integrated or tested. / مراجع للصيغة والإمكانات الموثقة لا لإثبات تنفيذ النظام.

1. Agent Skills open specification: https://agentskills.io/specification ; repository: https://github.com/agentskills/agentskills
2. OpenAI, Projects in ChatGPT: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
3. OpenAI, ChatGPT Work and Codex: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
4. Claude, Agent Skills documentation: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
5. Grok, Function calling: https://docs.grok.com/developers/tools/function-calling

## Change log / سجل التغييرات

- 0.1.0-draft — Initial bilingual charter, architecture, MVP scope and proposed acceptance gates. / تأسيس الوثيقة والمعمارية ونطاق الإصدار الأول ومعايير قبوله المقترحة.
