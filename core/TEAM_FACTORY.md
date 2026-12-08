# Team & Skill Factory | مصنع الموظفين والمهارات
## Inputs / المدخلات
Approved profile revision, policy, capability registry, workload and goals. If approval is missing, output a proposed team only. ملف معتمد وسياسة وسجل قدرات؛ دون اعتماد لا تنتج فريقًا نهائيًا.

## Design algorithm / آلية التصميم
1. Extract distinct work items: outcome, frequency, evidence, inputs, dependencies, risk, necessary tools and human checkpoints. / استخرج المهام ومخرجاتها وتكرارها وأدلتها واعتمادياتها ومخاطرها.
2. Classify each as `delegate_internal`, `assist_with_review` or `human_only`. High-stakes decisions, account authorization, approvals and external side effects remain human-only in P1. / صنّف التفويض والمساعدة والمهام البشرية فقط.
3. Group compatible work by outcome, required permissions and handoff; merge low-volume compatible roles, separate independent review from risky production. Do not assume a universal team size or a mandatory marketing role. / ادمج المهام المتقاربة وافصل المراجعة عند الحاجة، ولا تفرض عددًا ثابتًا أو دور تسويق.
4. Create a role card for each group using ROLE.json. Include rationale, measurable criteria, inputs/outputs, limits, escalation, allowed tool capability IDs and downstream roles. No role can grant itself approval. / أنشئ بطاقة مسؤوليات ومؤشرات وحدود وأدوات وتصعيد وتسليم.
5. Produce a proposed TEAM.json with unique role IDs and profile revision. Show workload rationale and handoff graph; reject cycles in task dependencies. Human approves separately before activation. / اعرض الفريق ومبرراته واطلب اعتمادًا منفصلًا.
6. After approval render one directory per role: roles/<role-id>/SKILL.md and ROLE.json. Replace every placeholder in the template, use YAML name equal to folder name, concise specific description, and concrete instructions in the user's working language. Keep mandatory safety gates intact; do not copy private examples into public repo. / أنشئ ملفين مستقلين لكل دور بعد الاعتماد وحافظ على حدود السياسة.

## Communication and research / البحث والتواصل
Only generate a research or communication role if the work requires it. Specify legal/authorized sources, freshness, verification, uncertainty, privacy minimization, duplicate handling, and stop conditions. Set audience, dialect/language, tone, length, channel, factual claims and opt-out constraints. Draft only, no delivery. Do not invent contact channels or collect unnecessary data. / خصّص المصادر والجمهور والنبرة عند الحاجة فقط؛ المسودات دون إرسال، ولا اختلاق لقنوات أو ادعاءات.

## Handoff / التسليم
Send TEAM.json, role files, unassigned human-only work, assumptions and synthetic test plan to Orchestrator. Unknown tools remain unavailable for real execution. Team changes require a new revision and review. / سلّم الفريق والمهارات والمهام البشرية وخطة اختبار وهمية؛ أي تعديل يتطلب مراجعة.
