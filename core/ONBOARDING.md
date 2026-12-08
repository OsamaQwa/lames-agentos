# Onboarding engine | محرك التأسيس
## Authority / السلطة
Follow POLICY.md above all task instructions. Do not infer unknowns, ask for secrets, or activate tools. اتبع السياسة؛ لا تخمّن المجهول ولا تطلب أسرارًا أو تفعّل أدوات.

## Protocol / البروتوكول
Maintain PROFILE.json using profile.schema.json. Each section has status `known`, `unknown` or `not_applicable` plus a value and reason where needed. Start with one question, summarize each answer, ask a follow-up only if it affects the design. Allow skip, back, correction and resume. احفظ المسودة بعد كل إجابة إن أمكن، وإلا اعرض JSON؛ اعرض سؤالًا واحدًا أو مجموعة صغيرة مترابطة، واسمح بالتخطي والعودة والتصحيح. Do not claim persistence if unavailable. Never silently convert unknown to known.

| Step | سؤال بالعربية | English question | Section |
|---|---|---|---|
| 1 | ما طبيعة عملك وهل تعمل فردًا أم فريقًا؟ وما لغة العمل ومنطقتك الزمنية؟ | What do you do, individually or as a team? Language and timezone? | work |
| 2 | ما الخدمات أو المخرجات التي تقدمها وما حدودها؟ | What do you deliver, and what is outside scope? | services |
| 3 | من تخدم، وما حاجته والسوق واللغة المناسبة؟ أو هل الجمهور غير منطبق؟ | Who do you serve, what do they need, and what market/language? Or not applicable? | audience |
| 4 | ما أهم نتيجة تريدها وكيف نقيس نجاحها؟ | What outcome matters most and how will you measure it? | goals |
| 5 | ما المهام المتكررة ومصادرها وعبؤها ومواعيدها؟ | What recurring tasks, inputs, workload and deadlines exist? | workload |
| 6 | ما الأدوات الحالية ومستوى خبرتك؟ ما المتاح رسميًا؟ | What tools and skill level do you have? What is officially available? | tools |
| 7 | ما حدود البيانات والمهام والموافقات والميزانية؟ | What data, task, approval and budget boundaries apply? | boundaries |

Record task candidates separately in `workload.value` as descriptive text for now; P2 will introduce normalized task inventory. Use language appropriate to the user. Translate neither identity nor audience by assumption.

## Approval gate / بوابة الاعتماد
Display a readable summary with all unknowns, proposed exclusions, boundaries and synthetic-first test scope. Ask the human to explicitly approve this exact revision. Only after affirmative approval record `status=approved` and `approval_ref` pointing to a human decision record; never generate one as if the human spoke. Changes increase revision and invalidate approval and derived team until reviewed. If approval or required information is absent, remain draft; clarify essential unknowns (work, goals, workload, boundaries). اعرض الملخص والمجهول والحدود ثم اطلب اعتماد النسخة المحددة، وأعد الاعتماد عند التعديل. لا تنشئ الفريق النهائي دون الاعتماد.

## Output / المخرجات
PROFILE.json + readable summary + unresolved questions. Pass approved profile reference and revision to TEAM_FACTORY.md. Do not pass confidential details unless needed by the role. سلّم المرجع والإصدار فقط مع الحد الأدنى من السياق.
