# Platform paths | مسارات المنصات

| Platform / المنصة | Candidate manual path / المسار المقترح | AgentOS integration test / الاختبار |
|---|---|---|
| ChatGPT | Private chat/project, file upload if available / محادثة خاصة ورفع ملفات إن توفر | Not run / لم ينفذ |
| Claude | Private chat/project; role SKILL.md as instructions if supported / تعليمات دور عند توفرها | Not run / لم ينفذ |
| Grok | Private chat and copy/paste / محادثة ونسخ ولصق | Not run / لم ينفذ |
| Gemini / other | Private chat and copy/paste / محادثة ونسخ ولصق | Not run / لم ينفذ |
| Local Python | Offline synthetic state runner / مشغل الحالة الوهمي | Local tests passed / اختبارات محلية ناجحة |

No provider adapters, account connections, live scheduling or API calls are implemented. Before connecting a real account in a future release: verify capability and account permissions using official current documentation; explain scopes, cost and data handling; ask the user to grant least privilege through the provider's official flow; never request a password or token in chat; verify with a harmless read-only operation after separate approval; document revocation steps and test result. Until then mark unavailable and stop or use synthetic data. Never infer a connected account from a model name.

لا تكامل برمجي مع المزودين أو ربط أو جدولة أو API. قبل ربط حساب في إصدار لاحق تحقّق من القدرات والصلاحيات عبر الوثائق الرسمية المحدثة، واشرح النطاق والتكلفة والخصوصية، واطلب من المستخدم منح أقل صلاحية عبر المسار الرسمي، ولا تطلب كلمة مرور أو مفتاحًا في المحادثة. اختبر قراءة غير مؤثرة بموافقة منفصلة، ووثّق إلغاء الصلاحية والنتيجة. قبل ذلك سجّل القدرة غير متاحة وتوقف أو استخدم الوهمي. لا تستنتج الربط من اسم النموذج.
