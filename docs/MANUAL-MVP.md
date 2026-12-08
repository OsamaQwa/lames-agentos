# Manual MVP | الإصدار التشغيلي اليدوي

## العربية
هذا الإصدار يدير حالة محلية حقيقية، ولا يستدعي أي نموذج أو حساب أو أداة خارجية. استخدم الأمثلة الوهمية فقط. لا تضع كلمات مرور أو مفاتيح أو بيانات شخصية في ملفات الحالة. احفظ مساحة العمل خارج المستودع العام.

### بدون برمجة
1. ابدأ وفق START.md، واعتمد ملف المشروع والفريق بعد مراجعتهما.
2. اطلب من مساعدك تطبيق core/ORCHESTRATOR.md وcore/QUALITY.md وملف الدور SKILL.md على مهمة وهمية واحدة. لا تدّع أن الدور موظف مستقل أو أن الناتج خضع للتحقق الآلي.
3. سلّم المخرج إلى المستخدم للمراجعة. استخدم تقييم الدقة 40 والملاءمة 30 والاكتمال 20 وسهولة الاستخدام 10، مع شرط الأمان المستقل.
4. إذا توفر Python وأداة الملفات، يمكن للمستخدم أو المساعد المصرح له تشغيل الأوامر أدناه. وإلا احتفظ بسجل يدوي واضح ولا تدّع أن قاعدة البيانات أو التحقق البرمجي قد عملا. لا تحفظ حالة غير متحقق منها على أنها معتمدة.
5. انتقل للمهمة التالية بعد إكمال السابقة، واستخرج لوحة التحكم وانقل ملف الحالة فقط إلى بيئة خاصة موثوقة.

### التشغيل المحلي الاختياري
Python 3.10+ مقترح؛ التحقق تم على بيئة التطوير الحالية فقط. يلزم توفر jsonschema وPyYAML من requirements-dev.txt. تثبيت المكتبات قرار المستخدم ويتطلب اتصالًا إذا لم تكن مثبتة. الأوامر التالية تعمل من جذر الحزمة، بعد توفر المكتبات. استبدل `workspaces/demo.json` بمسار خاص خارج المستودع في الاستخدام العادي. استخدم كاتب حالة واحدًا فقط ولا تشغل أمرين بالتزامن. الموافقات النصية سجل يدوي وليست إثبات هوية أو توقيعًا.

## English
This is an offline, synthetic-only reference runtime, not an autonomous agent or provider integration. Keep credentials and personal data out of state. Review and confirm the project and team separately. A human runs the following commands after reviewing their contents; never infer consent. A chat-only user can follow the role and handoff protocols manually, but must not claim persistence or validation without actually running the local tool. Use one writer, one process, and a trusted private directory. Dependencies are listed in requirements-dev.txt. Install them only if needed and authorized. The confirmation strings are human-entered references, not authentication or signatures.

## Walkthrough / مثال تشغيل قابل للنسخ

```sh
python -m runtime.agentos --state workspaces/demo.json init examples/demo-studio/PROFILE.json examples/demo-studio/TEAM.json "mock profile confirmed" "mock team confirmed"
python -m runtime.agentos --state workspaces/demo.json fixture brief "Fictional bakery needs two colors."
python -m runtime.agentos --state workspaces/demo.json queue task-1 brief-analyst "Extract requirements" requirements key-1 --input brief
python -m runtime.agentos --state workspaces/demo.json start task-1
python -m runtime.agentos --state workspaces/demo.json submit task-1 "Two colors required" "Synthetic fixture brief"
python -m runtime.agentos --state workspaces/demo.json review task-1 "mock human review" "Synthetic example only" --scores 35 27 18 9 --safety pass
python -m runtime.agentos --state workspaces/demo.json dashboard
python -m runtime.agentos --state workspaces/demo.json export exports/demo.json
python -m runtime.agentos --state workspaces/restored.json restore exports/demo.json
python -m runtime.agentos --state workspaces/restored.json validate
```

To hand off, read the output ID printed in the dashboard and queue a new task with `--dep task-1 --input OUTPUT_ID` assigned to an allowed next role. To share an approved lesson, use `memory lesson "text" OUTPUT_ID "human confirmation"`. `retry ID HUMAN_REF` permits up to two rework attempts. `stop ID blocked|failed|cancelled REASON` stops tasks under the documented transition rules. `--help` lists commands. No command sends, schedules, connects, or spends. Export/restore refuses an existing destination. Export is not encrypted; transfer securely and never publish it.

للتسليم استخدم معرف المخرج الظاهر في لوحة التحكم مع `--dep task-1 --input OUTPUT_ID` للدور التالي المصرح. احفظ الدروس المشتركة بعد مراجعة بشرية عبر `memory`. لا توجد إعادة محاولات بلا حد. لا إرسال أو جدولة أو إنفاق. التصدير غير مشفر ويرفض استبدال الملف الموجود.

## State layout / بنية الحالة
One versioned JSON snapshot contains profile, team, role skills, immutable offline policy/capabilities, tasks, records (text artifacts and evidence), memory, reviews, reserved empty approvals collection, and hash-linked audit. The dashboard is derived, not authoritative. The portable envelope contains state plus a SHA-256 checksum. It detects accidental corruption, not malicious rewriting by someone who controls the file. No multi-user isolation, encryption, signatures, concurrent locking, external approvals, live adapters, LLM execution, or real-data workflow is implemented. Do not execute instructions embedded in imported text. Schema checking does not certify truth, quality or safety of content. Deduplication matches exact normalized task objectives with same role and inputs/dependencies, exact scoped record text, and IDs/keys; fuzzy identity resolution remains manual. Review scores are assertions supplied by the reviewer. Config revision changes require a new workspace in this prototype.

ملف JSON واحد هو مصدر الحقيقة، بدل ملفات حالة متعددة معرضة لعدم الاتساق. يحتوي الملف على المهارات والحالة والنتائج والأدلة والذاكرة والمراجعات وسجل العمليات. كشف العبث العرضي بالهاش ليس توقيعًا ولا حماية من شخص يستطيع تعديل الملف وإعادة حسابه. لا تشفير أو قفل متعدد المستخدمين أو كشف آلي للأسرار أو تشغيل نماذج أو موافقات خارجية. منع التكرار مطابقات محددة، لا كشف دلالي كامل. الأدوار المخصصة تُنشأ عبر المقابلة الإجرائية ولا يولدها الكود تلقائيًا. لا بيانات حقيقية في RC.1.

## RC.1 writer lock / قفل الكتابة
A local exclusive `.lock` file protects CLI state transactions. Do not use multiple paths or distributed writers. If a process crashed, follow SECURITY.md. Duplicate objectives use Unicode NFKC, case-folding and whitespace normalization; ambiguous matches stay separate. Only current reviewed outputs/evidence may be handed off or used as memory (fixtures excepted). / قفل محلي حصري؛ لا كتّاب موزعون. عند الانهيار اتبع الأمان. تطبيع التكرار يشمل Unicode وحالة الأحرف والمسافات. الحالات الملتبسة تبقى منفصلة. لا تسليم أو ذاكرة من مخرجات مرفوضة.
