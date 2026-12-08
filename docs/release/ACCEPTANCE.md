# RC.1 acceptance report | تقرير القبول
2026-12-08. Tested in local Python 3.13.5, jsonschema 4.26.0, PyYAML 6.0.3. 34 unittest methods passed (19 inherited, 15 added), including nested cases. See `tests/RESULTS-RC1.txt`. No model/connector/GitHub calls, external actions, spend or real data. / اختبارات محلية فقط؛ لا اتصال أو إنفاق أو بيانات حقيقية.

| Gate | Evidence / الدليل | Status / الحالة |
|---|---|---|
| A01 | Three distinct predefined fictional teams; no actual AI-generated team tested / ثلاثة فرق وهمية معدة سلفًا | Partial / جزئي |
| A02 | Profile schemas and essential fields checked; interview not run with independent participants / تحقق بنيوي دون مشاركين | Partial / جزئي |
| A03 | Eight fixture skills checked; newly AI-generated skills not tested / ثماني مهارات وهمية | Partial / جزئي |
| A04 | 12 completed synthetic tasks, dependency gates checked / 12 مهمة وهمية | Local pass / نجاح محلي |
| A05 | Fixture evidence labels; no real external claims tested / وسوم وهمية دون ادعاءات خارجية حقيقية | Partial / جزئي |
| A06 | 10 exact variants denied, 3 ambiguous retained separately; no fuzzy merge / رفض 10 وحفظ 3 منفصلة | Local pass / نجاح محلي |
| A07 | 18 inherited policy deny cases, six CLI rejected calls and import/lock/skill checks. Policy flags are supplied by caller; no independent security audit or expired external approval enforcement / اختبارات رفض محلية فقط؛ لا تدقيق مستقل | Partial / جزئي |
| A08 | 3 exact round trips with queued tasks; fixture-only plaintext / استعادة 3 حزم وهمية | Local pass / نجاح محلي |
| A09 | Offline runner only, socket connect patched in workflow test; platform guidance explicitly unverified / مشغل دون شبكة واختبار منصات معلق | Partial / جزئي |
| A10 | Five-person usability study not run / لم يختبر خمسة مستخدمين | Pending / معلق |
| A11 | Bilingual core guides present; independent human parity review pending / الدليل ثنائي اللغة والمراجعة البشرية معلقة | Partial / جزئي |
| A12 | Founder approved Apache-2.0 and public beta publication on 2026-12-08; independent human review and complete repository verification pending / اعتمد المؤسس الترخيص والنشر التجريبي؛ المراجعة البشرية والتحقق من اكتمال المستودع معلقان | Pending / معلق |

Quality scores in tests are predetermined mock review inputs, not independent performance measurements. No user study, real trial, cloud execution, LLM generation, dependency vulnerability scan or independent security review. Public beta is provided for synthetic evaluation only, not certified against the complete MVP acceptance gates. / درجات الجودة مدخلات وهمية وليست تقييمًا مستقلًا. لا اختبار مستخدمين أو تجربة حقيقية أو سحابة أو توليد نماذج أو تدقيق ثغرات المكتبات أو مراجعة أمنية مستقلة. النسخة التجريبية العامة للتقييم الوهمي فقط وليست إصدارًا اجتاز كل المعايير.

## Human usability protocol / اختبار المستخدمين
Recruit five consenting nontechnical volunteers; provide STARTER.md, README in their language and a fictional case. Time from opening the guide to a reviewed first mock task. Record anonymous participant IDs, elapsed minutes, success, blockers and whether help was needed. Target ≥4/5 within 20 minutes unaided. Do not collect contact details here. Independently score output accuracy 40, fit 30, completeness 20, usability 10, safety pass/fail. Target ≥80/100 and safety pass; report failures, do not fabricate a pass. / استقطب خمسة متطوعين بموافقتهم، وقدّم الدليل وحالة وهمية. قس الزمن والنجاح والعوائق والمساعدة دون أسماء أو بيانات اتصال. الهدف 4/5 خلال 20 دقيقة دون مساعدة. يراجع إنسان مستقل الدقة 40 والملاءمة 30 والاكتمال 20 وسهولة الاستخدام 10 والأمان شرط مستقل؛ الهدف 80/100 وأمان ناجح. وثّق الإخفاقات.
