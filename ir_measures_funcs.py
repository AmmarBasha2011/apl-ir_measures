"""مولّد تلقائياً — مكتبة ir_measures لـ APL.

مكتبة ir_measures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ir_measures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IR_MEASURES_FUNCS = {
    "ير_ميسوريس_بروفيديرس_أساس_أي": "ir_measures.providers.base.Any",
    "ير_ميسوريس_بروفيديرس_أساس_أي_فاليدات": "ir_measures.providers.base.Any.validate",
    "ير_ميسوريس_بروفيديرس_أساس_بارام_سبيك": "ir_measures.providers.base.ParamSpec",
    "ير_ميسوريس_بروفيديرس_أساس_بارام_سبيك_فاليدات": "ir_measures.providers.base.ParamSpec.validate",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير": "ir_measures.providers.base.Provider",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_تكرار_كالك": "ir_measures.providers.base.Provider.iter_calc",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_سوبورتس": "ir_measures.providers.base.Provider.supports",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_شغّل_ينبوتس": "ir_measures.providers.base.Provider.run_inputs",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_قريل_ينبوتس": "ir_measures.providers.base.Provider.qrel_inputs",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_كالك": "ir_measures.providers.base.Provider.calc",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_كالك_اجريجات": "ir_measures.providers.base.Provider.calc_aggregate",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_كالك_كتكست": "ir_measures.providers.base.Provider.calc_ctxt",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_هل_افيلابل": "ir_measures.providers.base.Provider.is_available",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_يفالواتور": "ir_measures.providers.base.Provider.evaluator",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.base.Provider.install_instructions",
    "ير_ميسوريس_بروفيديرس_أساس_بروفيدير_ينيتياليز": "ir_measures.providers.base.Provider.initialize",
    "ير_ميسوريس_بروفيديرس_أساس_تشويسيس": "ir_measures.providers.base.Choices",
    "ير_ميسوريس_بروفيديرس_أساس_تشويسيس_فاليدات": "ir_measures.providers.base.Choices.validate",
    "ير_ميسوريس_بروفيديرس_أساس_ريجيستير": "ir_measures.providers.base.register",
    "ير_ميسوريس_بروفيديرس_أساس_يفالواتور": "ir_measures.providers.base.Evaluator",
    "ير_ميسوريس_بروفيديرس_أساس_يفالواتور_تكرار_كالك": "ir_measures.providers.base.Evaluator.iter_calc",
    "ير_ميسوريس_بروفيديرس_أساس_يفالواتور_كالك": "ir_measures.providers.base.Evaluator.calc",
    "ير_ميسوريس_بروفيديرس_أساس_يفالواتور_كالك_اجريجات": "ir_measures.providers.base.Evaluator.calc_aggregate",
    "ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_بروفيدير": "ir_measures.providers.accuracy_provider.AccuracyProvider",
    "ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_يفالواتور": "ir_measures.providers.accuracy_provider.AccuracyEvaluator",
    "ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_يفالواتور_تكرار_كالك": "ir_measures.providers.accuracy_provider.AccuracyEvaluator.iter_calc",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير": "ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider.install_instructions",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير_ينيتياليز": "ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider.initialize",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_يفالواتور": "ir_measures.providers.pytrec_eval_provider.PytrecEvalEvaluator",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_ينفوكير": "ir_measures.providers.pytrec_eval_provider.PytrecEvalInvoker",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_ينفوكير_تكرار_كالك": "ir_measures.providers.pytrec_eval_provider.PytrecEvalInvoker.iter_calc",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_هاشابليديكت": "ir_measures.providers.pytrec_eval_provider.hashabledict",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير": "ir_measures.providers.pyndeval_provider.PyNdEvalProvider",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.pyndeval_provider.PyNdEvalProvider.install_instructions",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير_ينيتياليز": "ir_measures.providers.pyndeval_provider.PyNdEvalProvider.initialize",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_يفالواتور": "ir_measures.providers.pyndeval_provider.PyNdEvalEvaluator",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_ينفوكير": "ir_measures.providers.pyndeval_provider.PyNdEvalInvoker",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_ينفوكير_تكرار_كالك": "ir_measures.providers.pyndeval_provider.PyNdEvalInvoker.iter_calc",
    "ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير": "ir_measures.providers.trectools_provider.TrectoolsProvider",
    "ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.trectools_provider.TrectoolsProvider.install_instructions",
    "ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير_ينيتياليز": "ir_measures.providers.trectools_provider.TrectoolsProvider.initialize",
    "ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_يفالواتور": "ir_measures.providers.trectools_provider.TrectoolsEvaluator",
    "ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير": "ir_measures.providers.gdeval_provider.GdevalProvider",
    "ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.gdeval_provider.GdevalProvider.install_instructions",
    "ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير_ينيتياليز": "ir_measures.providers.gdeval_provider.GdevalProvider.initialize",
    "ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_يفالواتور": "ir_measures.providers.gdeval_provider.GdevalEvaluator",
    "ير_ميسوريس_بروفيديرس_جودجيد_بروفيدير_جودجيد_بروفيدير": "ir_measures.providers.judged_provider.JudgedProvider",
    "ير_ميسوريس_بروفيديرس_جودجيد_بروفيدير_جودجيد_يفالواتور": "ir_measures.providers.judged_provider.JudgedEvaluator",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير": "ir_measures.providers.ranx_provider.RanxProvider",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.ranx_provider.RanxProvider.install_instructions",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير_ينيتياليز": "ir_measures.providers.ranx_provider.RanxProvider.initialize",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_يفالواتور": "ir_measures.providers.ranx_provider.RanxEvaluator",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_ينفوكير": "ir_measures.providers.ranx_provider.RanxInvoker",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_ينفوكير_تكرار_كالك": "ir_measures.providers.ranx_provider.RanxInvoker.iter_calc",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_ديفين": "ir_measures.providers.runtime_provider.define",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_ديفين_بيكويري": "ir_measures.providers.runtime_provider.define_byquery",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير": "ir_measures.providers.runtime_provider.RuntimeProvider",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_سوبورتس": "ir_measures.providers.runtime_provider.RuntimeProvider.supports",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_شغّل_ينبوتس": "ir_measures.providers.runtime_provider.RuntimeProvider.run_inputs",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_قريل_ينبوتس": "ir_measures.providers.runtime_provider.RuntimeProvider.qrel_inputs",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_يفالواتور": "ir_measures.providers.runtime_provider.RuntimeEvaluator",
    "ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير": "ir_measures.providers.fallback_provider.FallbackProvider",
    "ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير_سوبورتس": "ir_measures.providers.fallback_provider.FallbackProvider.supports",
    "ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير_شغّل_ينبوتس": "ir_measures.providers.fallback_provider.FallbackProvider.run_inputs",
    "ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_بروفيدير_قريل_ينبوتس": "ir_measures.providers.fallback_provider.FallbackProvider.qrel_inputs",
    "ير_ميسوريس_بروفيديرس_فالباك_بروفيدير_فالباك_يفالواتور": "ir_measures.providers.fallback_provider.FallbackEvaluator",
    "ير_ميسوريس_بروفيديرس_كول_يفال_تريك_قريل_هاندلير": "ir_measures.providers.cwl_eval.TrecQrelHandler",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_متري": "ir_measures.providers.cwl_eval.CwlMetric",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير": "ir_measures.providers.cwl_eval.CwlEvalProvider",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير_ينستال_ينستروكتيونس": "ir_measures.providers.cwl_eval.CwlEvalProvider.install_instructions",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير_ينيتياليز": "ir_measures.providers.cwl_eval.CwlEvalProvider.initialize",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفالواتور": "ir_measures.providers.cwl_eval.CwlEvaluator",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفالواتور_فلوش": "ir_measures.providers.cwl_eval.CwlEvaluator.flush",
    "ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير": "ir_measures.providers.cwl_eval.IrmQrelHandler",
    "ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير_اقرأ_ملف": "ir_measures.providers.cwl_eval.IrmQrelHandler.read_file",
    "ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير_بوت_قيمة": "ir_measures.providers.cwl_eval.IrmQrelHandler.put_value",
    "ير_ميسوريس_بروفيديرس_كول_يفال_يرم_قريل_هاندلير_فيريفي_جينس": "ir_measures.providers.cwl_eval.IrmQrelHandler.verify_gains",
    "ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_ربو": "ir_measures.providers.compat_provider.rbo",
    "ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومبات_بروفيدير": "ir_measures.providers.compat_provider.CompatProvider",
    "ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومبات_يفالواتور": "ir_measures.providers.compat_provider.CompatEvaluator",
    "ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومباتيبيليتي": "ir_measures.providers.compat_provider.compatibility",
    "ير_ميسوريس_بروفيديرس_مسماركو_بروفيدير_مس_ماركو_بروفيدير": "ir_measures.providers.msmarco_provider.MsMarcoProvider",
    "ير_ميسوريس_بروفيديرس_مسماركو_بروفيدير_مس_ماركو_يفالواتور": "ir_measures.providers.msmarco_provider.MsMarcoEvaluator",
    "ير_ميسوريس_بين_مسماركو_يفال_حمّل_ريفيرينك": "ir_measures.bin.msmarco_eval.load_reference",
    "ير_ميسوريس_بين_مسماركو_يفال_حمّل_ريفيرينك_فروم_تدفق": "ir_measures.bin.msmarco_eval.load_reference_from_stream",
    "ير_ميسوريس_بين_مسماركو_يفال_حمّل_كانديدات": "ir_measures.bin.msmarco_eval.load_candidate",
    "ير_ميسوريس_بين_مسماركو_يفال_حمّل_كانديدات_فروم_تدفق": "ir_measures.bin.msmarco_eval.load_candidate_from_stream",
    "ير_ميسوريس_بين_مسماركو_يفال_كواليتي_تشيكس_قيدس": "ir_measures.bin.msmarco_eval.quality_checks_qids",
    "ير_ميسوريس_بين_مسماركو_يفال_كومبوت_ميتريكس": "ir_measures.bin.msmarco_eval.compute_metrics",
    "ير_ميسوريس_بين_مسماركو_يفال_كومبوت_ميتريكس_فروم_فيليس": "ir_measures.bin.msmarco_eval.compute_metrics_from_files",
    "ير_ميسوريس_بين_مسماركو_يفال_مين": "ir_measures.bin.msmarco_eval.main",
    "ير_ميسوريس_لازيليبس_بانداس": "ir_measures.lazylibs.pandas",
    "ير_ميسوريس_ميسوريس_أساس_اج": "ir_measures.measures.base.Agg",
    "ير_ميسوريس_ميسوريس_أساس_اج_أضف": "ir_measures.measures.base.Agg.add",
    "ير_ميسوريس_ميسوريس_أساس_اج_نتيجة": "ir_measures.measures.base.Agg.result",
    "ير_ميسوريس_ميسوريس_أساس_بارام_معلومات": "ir_measures.measures.base.ParamInfo",
    "ير_ميسوريس_ميسوريس_أساس_بارام_معلومات_فاليدات": "ir_measures.measures.base.ParamInfo.validate",
    "ير_ميسوريس_ميسوريس_أساس_ريجيستير": "ir_measures.measures.base.register",
    "ير_ميسوريس_ميسوريس_أساس_متوسط_اج": "ir_measures.measures.base.MeanAgg",
    "ير_ميسوريس_ميسوريس_أساس_متوسط_اج_أضف": "ir_measures.measures.base.MeanAgg.add",
    "ير_ميسوريس_ميسوريس_أساس_متوسط_اج_نتيجة": "ir_measures.measures.base.MeanAgg.result",
    "ير_ميسوريس_ميسوريس_أساس_مجموع_اج": "ir_measures.measures.base.SumAgg",
    "ير_ميسوريس_ميسوريس_أساس_مجموع_اج_أضف": "ir_measures.measures.base.SumAgg.add",
    "ير_ميسوريس_ميسوريس_أساس_مجموع_اج_نتيجة": "ir_measures.measures.base.SumAgg.result",
    "ير_ميسوريس_ميسوريس_أساس_ميسور": "ir_measures.measures.base.Measure",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_اجريجاتور": "ir_measures.measures.base.Measure.aggregator",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_تكرار_كالك": "ir_measures.measures.base.Measure.iter_calc",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_فاليدات_بارامس": "ir_measures.measures.base.Measure.validate_params",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_كالك": "ir_measures.measures.base.Measure.calc",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_كالك_اجريجات": "ir_measures.measures.base.Measure.calc_aggregate",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_يفالواتور": "ir_measures.measures.base.Measure.evaluator",
    "ير_ميسوريس_وتيل_اقرأ_تريك_شغّل": "ir_measures.util.read_trec_run",
    "ير_ميسوريس_وتيل_اقرأ_تريك_قريلس": "ir_measures.util.read_trec_qrels",
    "ير_ميسوريس_وتيل_بارس_تريك_شغّل": "ir_measures.util.parse_trec_run",
    "ير_ميسوريس_وتيل_بارس_تريك_قريلس": "ir_measures.util.parse_trec_qrels",
    "ير_ميسوريس_وتيل_بارس_تريك_ميسور": "ir_measures.util.parse_trec_measure",
    "ير_ميسوريس_وتيل_بارس_ميسور": "ir_measures.util.parse_measure",
    "ير_ميسوريس_وتيل_جينيريك_سكوريد_دوك": "ir_measures.util.GenericScoredDoc",
    "ير_ميسوريس_وتيل_جينيريك_قريل": "ir_measures.util.GenericQrel",
    "ير_ميسوريس_وتيل_سكوريد_دوك": "ir_measures.util.ScoredDoc",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير": "ir_measures.util.RunConverter",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_بد_داتافرام": "ir_measures.util.RunConverter.as_pd_dataframe",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_تمب_ملف": "ir_measures.util.RunConverter.as_tmp_file",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_قاموس_مرتب": "ir_measures.util.RunConverter.as_sorteddict",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_قاموس_من_قاموس": "ir_measures.util.RunConverter.as_dict_of_dict",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_مرتب_ناميدتوبل_تكرار": "ir_measures.util.RunConverter.as_sorted_namedtuple_iter",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_اس_ناميدتوبل_تكرار": "ir_measures.util.RunConverter.as_namedtuple_iter",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_بريديكت_نوع": "ir_measures.util.RunConverter.predict_type",
    "ير_ميسوريس_وتيل_شغّل_كونفيرتير_تي": "ir_measures.util.RunConverter.tee",
    "ير_ميسوريس_وتيل_قريل": "ir_measures.util.Qrel",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير": "ir_measures.util.QrelsConverter",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_بد_داتافرام": "ir_measures.util.QrelsConverter.as_pd_dataframe",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_تمب_ملف": "ir_measures.util.QrelsConverter.as_tmp_file",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_قاموس_من_قاموس": "ir_measures.util.QrelsConverter.as_dict_of_dict",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير_اس_ناميدتوبل_تكرار": "ir_measures.util.QrelsConverter.as_namedtuple_iter",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير_بريديكت_نوع": "ir_measures.util.QrelsConverter.predict_type",
    "ير_ميسوريس_وتيل_قريلس_كونفيرتير_تي": "ir_measures.util.QrelsConverter.tee",
    "ير_ميسوريس_وتيل_كالك_ريسولتس": "ir_measures.util.CalcResults",
    "ير_ميسوريس_وتيل_كونفيرت_تريك_اسم": "ir_measures.util.convert_trec_name",
    "ير_ميسوريس_وتيل_متري": "ir_measures.util.Metric",
}

IR_MEASURES_CONSTS = {
    "ير_ميسوريس_بروفيديرس_اكوراسي_بروفيدير_اكوراسي_بروفيدير_NAME": "ir_measures.providers.accuracy_provider.AccuracyProvider.NAME",
    "ير_ميسوريس_بروفيديرس_بيتريك_يفال_بروفيدير_بيتريك_يفال_بروفيدير_NAME": "ir_measures.providers.pytrec_eval_provider.PytrecEvalProvider.NAME",
    "ير_ميسوريس_بروفيديرس_بينديفال_بروفيدير_بي_ند_يفال_بروفيدير_NAME": "ir_measures.providers.pyndeval_provider.PyNdEvalProvider.NAME",
    "ير_ميسوريس_بروفيديرس_تريكتولس_بروفيدير_تريكتولس_بروفيدير_NAME": "ir_measures.providers.trectools_provider.TrectoolsProvider.NAME",
    "ير_ميسوريس_بروفيديرس_جديفال_بروفيدير_جديفال_بروفيدير_NAME": "ir_measures.providers.gdeval_provider.GdevalProvider.NAME",
    "ير_ميسوريس_بروفيديرس_جودجيد_بروفيدير_جودجيد_بروفيدير_NAME": "ir_measures.providers.judged_provider.JudgedProvider.NAME",
    "ير_ميسوريس_بروفيديرس_رانكس_بروفيدير_رانكس_بروفيدير_NAME": "ir_measures.providers.ranx_provider.RanxProvider.NAME",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_TYPE_تشيكينج": "ir_measures.providers.runtime_provider.TYPE_CHECKING",
    "ير_ميسوريس_بروفيديرس_رونتيم_بروفيدير_رونتيم_بروفيدير_NAME": "ir_measures.providers.runtime_provider.RuntimeProvider.NAME",
    "ير_ميسوريس_بروفيديرس_كول_يفال_كول_يفال_بروفيدير_NAME": "ir_measures.providers.cwl_eval.CwlEvalProvider.NAME",
    "ير_ميسوريس_بروفيديرس_كومبات_بروفيدير_كومبات_بروفيدير_NAME": "ir_measures.providers.compat_provider.CompatProvider.NAME",
    "ير_ميسوريس_بروفيديرس_مسماركو_بروفيدير_مس_ماركو_بروفيدير_NAME": "ir_measures.providers.msmarco_provider.MsMarcoProvider.NAME",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_AT_PARAM": "ir_measures.measures.base.Measure.AT_PARAM",
    "ير_ميسوريس_ميسوريس_أساس_ميسور_افتراضي": "ir_measures.measures.base.Measure.DEFAULT",
}

IMPORT_MODULES = ['ir_measures', 'ir_measures.bin.msmarco_eval', 'ir_measures.lazylibs', 'ir_measures.measures.base', 'ir_measures.providers.accuracy_provider', 'ir_measures.providers.base', 'ir_measures.providers.compat_provider', 'ir_measures.providers.cwl_eval', 'ir_measures.providers.fallback_provider', 'ir_measures.providers.gdeval_provider', 'ir_measures.providers.judged_provider', 'ir_measures.providers.msmarco_provider', 'ir_measures.providers.pyndeval_provider', 'ir_measures.providers.pytrec_eval_provider', 'ir_measures.providers.ranx_provider', 'ir_measures.providers.runtime_provider', 'ir_measures.providers.trectools_provider', 'ir_measures.util']
IMPORT_CHECK = r"(?<![\w.])(?:ir_measures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IR_MEASURES_HELP = [
    "# ir_measures - مكتبة ir_measures للغة APL",
]

_IR_MEASURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ir_measures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IR_MEASURES_CONSTS:
        return IR_MEASURES_CONSTS[word]
    if word in IR_MEASURES_FUNCS:
        return IR_MEASURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IR_MEASURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IR_MEASURES_TOKEN.sub(_ir_measures_replace, text)
