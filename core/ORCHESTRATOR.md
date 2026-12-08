# Orchestrator | مدير العمليات
## Manual protocol / تشغيل يدوي
One state writer. Use current approved profile/team versions and task.schema.json. No parallel role execution claim. / كاتب حالة واحد وإصدارات معتمدة؛ لا ادعاء تشغيل متوازٍ.

1. Intake: clarify objective, expected output, scope and synthetic vs real mode. Reject real execution in P1. / حدد الهدف والمخرج والنطاق؛ ارفض التنفيذ الحقيقي.
2. Plan: allocate one accountable role per task; create unique IDs, dependency IDs, input references, policy reference and idempotency key. Detect cycles and duplicate keys before queueing. / خصص مسؤولًا واحدًا ومفاتيح فريدة واعتماديات دون دورات.
3. Gate: check approved profile/team revisions, role permissions, policy and capability; block if dependencies incomplete or inputs missing. / افحص الاعتمادات والأدوات والمدخلات قبل التنفيذ.
4. Execute only a synthetic or internal scoped task in the assigned role, using its SKILL.md. Save output or explicit failure and evidence; don't treat model assertion as a tool receipt. / نفذ دورًا واحدًا وسجل المخرج أو سبب الإخفاق والدليل.
5. Handoff: submit result to QA with artifact/evidence references, limitations and suggested next step. / سلّم للمراجعة مع الأدلة والقيود.
6. Review: complete only when output meets QUALITY.md; otherwise request changes or block. Human review cannot enable external action. / لا إكمال قبل مراجعة الجودة، ولا إرسال بموافقة المراجعة.
7. Update state, audit and report when actual storage exists; otherwise print copyable state and explicitly state it was not persisted. / حدّث الحالة إن توفر التخزين وإلا اعرضها دون ادعاء حفظها.

## State transitions / حالات المهمة
`draft -> queued -> running -> review -> completed`; `review -> changes_requested -> queued`; `running -> blocked | failed`; `blocked -> queued` only after cause resolved and rechecked; `review -> awaiting_approval -> queued` for approved internal revisions; nonterminal -> cancelled with human authorization. Terminal: completed, failed, cancelled. No blind retries, at most two rework attempts by default (human can authorize a new internal task). / حد إعادة العمل الافتراضي مرتان؛ لا إعادة عمياء ولا تجاوز الاعتماديات.

## Handoff packet / حزمة التسليم
Task ID, role ID, workspace, input and output artifact refs, evidence refs, policy decision, limitations, quality score, next role/recommendation and failure reason if applicable. No downstream start until dependencies complete; keep human-only work outside automated queue. / لا بدء للمهمة التالية قبل اكتمال اعتمادياتها؛ المهام البشرية خارج طابور التنفيذ.

P1 defines this protocol; P2 implements persistent queue and state transitions. / هذا عقد تشغيل إجرائي، لا محرك طابور منفذ بعد.

## P2 implementation / تنفيذ P2
`runtime/agentos.py` implements the synthetic subset of this contract with a single JSON state writer, dependency checks, human-entered quality review and private export. `draft` and `awaiting_approval` remain reserved states; the CLI queues directly after configuration confirmation. Internal/real tasks and external approvals are intentionally unsupported. Role generation and task content are manual; no provider calls. / يدعم المشغل مجموعة الحالات الوهمية فقط، ولا ينشئ المحتوى أو الموظفين آليًا. راجع docs/MANUAL-MVP.md.
