# مكتبة ir_measures للغة APL

مكتبة ir_measures للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ir_measures`.

## التثبيت

```
عمار مكتبة تحميل ir_measures
```

أو من داخل مشروعك:

```apl
استورد ir_measures
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ir_measures`، فلازم تكون متسطبة:

```
pip install ir_measures
```

## الكلمات اللي بتضيفها

**155 عنصراً عربياً** (الدوال: 141، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ير_ميسوريس_بروفيديرس_أساس_أي` | `ir_measures.providers.base.Any` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_أي_فاليدات` | `ir_measures.providers.base.Any.validate` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بارام_سبيك` | `ir_measures.providers.base.ParamSpec` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بارام_سبيك_فاليدات` | `ir_measures.providers.base.ParamSpec.validate` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير` | `ir_measures.providers.base.Provider` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_تكرار_كالك` | `ir_measures.providers.base.Provider.iter_calc` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_سوبورتس` | `ir_measures.providers.base.Provider.supports` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_شغّل_ينبوتس` | `ir_measures.providers.base.Provider.run_inputs` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_قريل_ينبوتس` | `ir_measures.providers.base.Provider.qrel_inputs` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_كالك` | `ir_measures.providers.base.Provider.calc` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_كالك_اجريجات` | `ir_measures.providers.base.Provider.calc_aggregate` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_كالك_كتكست` | `ir_measures.providers.base.Provider.calc_ctxt` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_هل_افيلابل` | `ir_measures.providers.base.Provider.is_available` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_يفالواتور` | `ir_measures.providers.base.Provider.evaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.base.Provider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_بروفيدير_ينيتياليز` | `ir_measures.providers.base.Provider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_تشويسيس` | `ir_measures.providers.base.Choices` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_تشويسيس_فاليدات` | `ir_measures.providers.base.Choices.validate` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_ريجيستير` | `ir_measures.providers.base.register` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_يفالواتور` | `ir_measures.providers.base.Evaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_يفالواتور_تكرار_كالك` | `ir_measures.providers.base.Evaluator.iter_calc` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_يفالواتور_كالك` | `ir_measures.providers.base.Evaluator.calc` | دالة |
| `ير_ميسوريس_بروفيديرس_أساس_يفالواتور_كالك_اجريجات` | `ir_measures.providers.base.Evaluator.calc_aggregate` | دالة |
| `ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_بروفيدير` | `ir_measures.providers.accuracy_provider.AccuracyProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_يفالواتور` | `ir_measures.providers.accuracy_provider.AccuracyEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_يفالواتور_تكرار_كالك` | `ir_measures.providers.accuracy_provider.AccuracyEvaluator.iter_calc` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير_ينيتياليز` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_يفالواتور` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_ينفوكير` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalInvoker` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_ينفوكير_تكرار_كالك` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalInvoker.iter_calc` | دالة |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_هاشابليديكت` | `ir_measures.providers.pytrec_eval_provider.hashabledict` | دالة |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير` | `ir_measures.providers.pyndeval_provider.PyNdEvalProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.pyndeval_provider.PyNdEvalProvider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير_ينيتياليز` | `ir_measures.providers.pyndeval_provider.PyNdEvalProvider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_يفالواتور` | `ir_measures.providers.pyndeval_provider.PyNdEvalEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_ينفوكير` | `ir_measures.providers.pyndeval_provider.PyNdEvalInvoker` | دالة |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_ينفوكير_تكرار_كالك` | `ir_measures.providers.pyndeval_provider.PyNdEvalInvoker.iter_calc` | دالة |
| `ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير` | `ir_measures.providers.trectools_provider.TrectoolsProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.trectools_provider.TrectoolsProvider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير_ينيتياليز` | `ir_measures.providers.trectools_provider.TrectoolsProvider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_يفالواتور` | `ir_measures.providers.trectools_provider.TrectoolsEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير` | `ir_measures.providers.gdeval_provider.GdevalProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.gdeval_provider.GdevalProvider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير_ينيتياليز` | `ir_measures.providers.gdeval_provider.GdevalProvider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_يفالواتور` | `ir_measures.providers.gdeval_provider.GdevalEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_جودجيد_بروفيدير_جودجيد_بروفيدير` | `ir_measures.providers.judged_provider.JudgedProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_جودجيد_بروفيدير_جودجيد_يفالواتور` | `ir_measures.providers.judged_provider.JudgedEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير` | `ir_measures.providers.ranx_provider.RanxProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.ranx_provider.RanxProvider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير_ينيتياليز` | `ir_measures.providers.ranx_provider.RanxProvider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_يفالواتور` | `ir_measures.providers.ranx_provider.RanxEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_ينفوكير` | `ir_measures.providers.ranx_provider.RanxInvoker` | دالة |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_ينفوكير_تكرار_كالك` | `ir_measures.providers.ranx_provider.RanxInvoker.iter_calc` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_ديفين` | `ir_measures.providers.runtime_provider.define` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_ديفين_بيكويري` | `ir_measures.providers.runtime_provider.define_byquery` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير` | `ir_measures.providers.runtime_provider.RuntimeProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_سوبورتس` | `ir_measures.providers.runtime_provider.RuntimeProvider.supports` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_شغّل_ينبوتس` | `ir_measures.providers.runtime_provider.RuntimeProvider.run_inputs` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_قريل_ينبوتس` | `ir_measures.providers.runtime_provider.RuntimeProvider.qrel_inputs` | دالة |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_يفالواتور` | `ir_measures.providers.runtime_provider.RuntimeEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير` | `ir_measures.providers.fallback_provider.FallbackProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير_سوبورتس` | `ir_measures.providers.fallback_provider.FallbackProvider.supports` | دالة |
| `ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير_شغّل_ينبوتس` | `ir_measures.providers.fallback_provider.FallbackProvider.run_inputs` | دالة |
| `ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير_قريل_ينبوتس` | `ir_measures.providers.fallback_provider.FallbackProvider.qrel_inputs` | دالة |
| `ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_يفالواتور` | `ir_measures.providers.fallback_provider.FallbackEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_تريك_قريل_هاندلير` | `ir_measures.providers.cwl_eval.TrecQrelHandler` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_متري` | `ir_measures.providers.cwl_eval.CwlMetric` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير` | `ir_measures.providers.cwl_eval.CwlEvalProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير_ينستال_ينستروكتيونس` | `ir_measures.providers.cwl_eval.CwlEvalProvider.install_instructions` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير_ينيتياليز` | `ir_measures.providers.cwl_eval.CwlEvalProvider.initialize` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفالواتور` | `ir_measures.providers.cwl_eval.CwlEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفالواتور_فلوش` | `ir_measures.providers.cwl_eval.CwlEvaluator.flush` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير` | `ir_measures.providers.cwl_eval.IrmQrelHandler` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير_اقرأ_ملف` | `ir_measures.providers.cwl_eval.IrmQrelHandler.read_file` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير_بوت_قيمة` | `ir_measures.providers.cwl_eval.IrmQrelHandler.put_value` | دالة |
| `ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير_فيريفي_جينس` | `ir_measures.providers.cwl_eval.IrmQrelHandler.verify_gains` | دالة |
| `ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_ربو` | `ir_measures.providers.compat_provider.rbo` | دالة |
| `ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومبات_بروفيدير` | `ir_measures.providers.compat_provider.CompatProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومبات_يفالواتور` | `ir_measures.providers.compat_provider.CompatEvaluator` | دالة |
| `ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومباتيبيليتي` | `ir_measures.providers.compat_provider.compatibility` | دالة |
| `ير_ميسوريس_بروفيديرس_مسماركو_بروفيدير_مس_ماركو_بروفيدير` | `ir_measures.providers.msmarco_provider.MsMarcoProvider` | دالة |
| `ير_ميسوريس_بروفيديرس_مسماركو_بروفيدير_مس_ماركو_يفالواتور` | `ir_measures.providers.msmarco_provider.MsMarcoEvaluator` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_حمّل_ريفيرينك` | `ir_measures.bin.msmarco_eval.load_reference` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_حمّل_ريفيرينك_فروم_تدفق` | `ir_measures.bin.msmarco_eval.load_reference_from_stream` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_حمّل_كانديدات` | `ir_measures.bin.msmarco_eval.load_candidate` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_حمّل_كانديدات_فروم_تدفق` | `ir_measures.bin.msmarco_eval.load_candidate_from_stream` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_كواليتي_تشيكس_قيدس` | `ir_measures.bin.msmarco_eval.quality_checks_qids` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_كومبوت_ميتريكس` | `ir_measures.bin.msmarco_eval.compute_metrics` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_كومبوت_ميتريكس_فروم_فيليس` | `ir_measures.bin.msmarco_eval.compute_metrics_from_files` | دالة |
| `ير_ميسوريس_بين_مسماركو_يفال_مين` | `ir_measures.bin.msmarco_eval.main` | دالة |
| `ير_ميسوريس_لازيليبس_بانداس` | `ir_measures.lazylibs.pandas` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_اج` | `ir_measures.measures.base.Agg` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_اج_أضف` | `ir_measures.measures.base.Agg.add` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_اج_نتيجة` | `ir_measures.measures.base.Agg.result` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_بارام_معلومات` | `ir_measures.measures.base.ParamInfo` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_بارام_معلومات_فاليدات` | `ir_measures.measures.base.ParamInfo.validate` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ريجيستير` | `ir_measures.measures.base.register` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_متوسط_اج` | `ir_measures.measures.base.MeanAgg` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_متوسط_اج_أضف` | `ir_measures.measures.base.MeanAgg.add` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_متوسط_اج_نتيجة` | `ir_measures.measures.base.MeanAgg.result` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_مجموع_اج` | `ir_measures.measures.base.SumAgg` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_مجموع_اج_أضف` | `ir_measures.measures.base.SumAgg.add` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_مجموع_اج_نتيجة` | `ir_measures.measures.base.SumAgg.result` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور` | `ir_measures.measures.base.Measure` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_اجريجاتور` | `ir_measures.measures.base.Measure.aggregator` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_تكرار_كالك` | `ir_measures.measures.base.Measure.iter_calc` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_فاليدات_بارامس` | `ir_measures.measures.base.Measure.validate_params` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_كالك` | `ir_measures.measures.base.Measure.calc` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_كالك_اجريجات` | `ir_measures.measures.base.Measure.calc_aggregate` | دالة |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_يفالواتور` | `ir_measures.measures.base.Measure.evaluator` | دالة |
| `ير_ميسوريس_وتيل_اقرأ_تريك_شغّل` | `ir_measures.util.read_trec_run` | دالة |
| `ير_ميسوريس_وتيل_اقرأ_تريك_قريلس` | `ir_measures.util.read_trec_qrels` | دالة |
| `ير_ميسوريس_وتيل_بارس_تريك_شغّل` | `ir_measures.util.parse_trec_run` | دالة |
| `ير_ميسوريس_وتيل_بارس_تريك_قريلس` | `ir_measures.util.parse_trec_qrels` | دالة |
| `ير_ميسوريس_وتيل_بارس_تريك_ميسور` | `ir_measures.util.parse_trec_measure` | دالة |
| `ير_ميسوريس_وتيل_بارس_ميسور` | `ir_measures.util.parse_measure` | دالة |
| `ير_ميسوريس_وتيل_جينيريك_سكوريد_دوك` | `ir_measures.util.GenericScoredDoc` | دالة |
| `ير_ميسوريس_وتيل_جينيريك_قريل` | `ir_measures.util.GenericQrel` | دالة |
| `ير_ميسوريس_وتيل_سكوريد_دوك` | `ir_measures.util.ScoredDoc` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير` | `ir_measures.util.RunConverter` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_بد_داتافرام` | `ir_measures.util.RunConverter.as_pd_dataframe` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_تمب_ملف` | `ir_measures.util.RunConverter.as_tmp_file` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_قاموس_مرتب` | `ir_measures.util.RunConverter.as_sorteddict` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_قاموس_من_قاموس` | `ir_measures.util.RunConverter.as_dict_of_dict` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_مرتب_ناميدتوبل_تكرار` | `ir_measures.util.RunConverter.as_sorted_namedtuple_iter` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_ناميدتوبل_تكرار` | `ir_measures.util.RunConverter.as_namedtuple_iter` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_بريديكت_نوع` | `ir_measures.util.RunConverter.predict_type` | دالة |
| `ير_ميسوريس_وتيل_شغّل_كونفيرتير_تي` | `ir_measures.util.RunConverter.tee` | دالة |
| `ير_ميسوريس_وتيل_قريل` | `ir_measures.util.Qrel` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير` | `ir_measures.util.QrelsConverter` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_بد_داتافرام` | `ir_measures.util.QrelsConverter.as_pd_dataframe` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_تمب_ملف` | `ir_measures.util.QrelsConverter.as_tmp_file` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_قاموس_من_قاموس` | `ir_measures.util.QrelsConverter.as_dict_of_dict` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_ناميدتوبل_تكرار` | `ir_measures.util.QrelsConverter.as_namedtuple_iter` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير_بريديكت_نوع` | `ir_measures.util.QrelsConverter.predict_type` | دالة |
| `ير_ميسوريس_وتيل_قريلس_كونفيرتير_تي` | `ir_measures.util.QrelsConverter.tee` | دالة |
| `ير_ميسوريس_وتيل_كالك_ريسولتس` | `ir_measures.util.CalcResults` | دالة |
| `ير_ميسوريس_وتيل_كونفيرت_تريك_اسم` | `ir_measures.util.convert_trec_name` | دالة |
| `ير_ميسوريس_وتيل_متري` | `ir_measures.util.Metric` | دالة |
| `ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_بروفيدير_NAME` | `ir_measures.providers.accuracy_provider.AccuracyProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير_NAME` | `ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير_NAME` | `ir_measures.providers.pyndeval_provider.PyNdEvalProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير_NAME` | `ir_measures.providers.trectools_provider.TrectoolsProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير_NAME` | `ir_measures.providers.gdeval_provider.GdevalProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_جودجيد_بروفيدير_جودجيد_بروفيدير_NAME` | `ir_measures.providers.judged_provider.JudgedProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير_NAME` | `ir_measures.providers.ranx_provider.RanxProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_TYPE_تشيكينج` | `ir_measures.providers.runtime_provider.TYPE_CHECKING` | ثابت |
| `ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_NAME` | `ir_measures.providers.runtime_provider.RuntimeProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير_NAME` | `ir_measures.providers.cwl_eval.CwlEvalProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومبات_بروفيدير_NAME` | `ir_measures.providers.compat_provider.CompatProvider.NAME` | ثابت |
| `ير_ميسوريس_بروفيديرس_مسماركو_بروفيدير_مس_ماركو_بروفيدير_NAME` | `ir_measures.providers.msmarco_provider.MsMarcoProvider.NAME` | ثابت |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_AT_PARAM` | `ir_measures.measures.base.Measure.AT_PARAM` | ثابت |
| `ير_ميسوريس_ميسوريس_أساس_ميسور_افتراضي` | `ir_measures.measures.base.Measure.DEFAULT` | ثابت |
