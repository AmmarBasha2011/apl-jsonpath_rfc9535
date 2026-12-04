"""مولّد تلقائياً — مكتبة jsonpath_rfc9535 لـ APL.

مكتبة jsonpath_rfc9535 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonpath_rfc9535، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONPATH_RFC9535_FUNCS = {
    "جسونباث_رفك_9535_بارس_بارسير": "jsonpath_rfc9535.parse.Parser",
    "جسونباث_رفك_9535_بارس_بارسير_بارس": "jsonpath_rfc9535.parse.Parser.parse",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_براكيتيد_سيليكتيون": "jsonpath_rfc9535.parse.Parser.parse_bracketed_selection",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_بريفيكس_يكسبريسيون": "jsonpath_rfc9535.parse.Parser.parse_prefix_expression",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_بولين": "jsonpath_rfc9535.parse.Parser.parse_boolean",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_روت_كويري": "jsonpath_rfc9535.parse.Parser.parse_root_query",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_ريلاتيف_كويري": "jsonpath_rfc9535.parse.Parser.parse_relative_query",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_سيليكتورس": "jsonpath_rfc9535.parse.Parser.parse_selectors",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_شريحة": "jsonpath_rfc9535.parse.Parser.parse_slice",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_صفّي_سيليكتور": "jsonpath_rfc9535.parse.Parser.parse_filter_selector",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_صفّي_يكسبريسيون": "jsonpath_rfc9535.parse.Parser.parse_filter_expression",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_عشري_ليتيرال": "jsonpath_rfc9535.parse.Parser.parse_float_literal",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_فونكتيون_يكستينسيون": "jsonpath_rfc9535.parse.Parser.parse_function_extension",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_كويري": "jsonpath_rfc9535.parse.Parser.parse_query",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_مجمّع_يكسبريسيون": "jsonpath_rfc9535.parse.Parser.parse_grouped_expression",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_نص_ليتيرال": "jsonpath_rfc9535.parse.Parser.parse_string_literal",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_نول": "jsonpath_rfc9535.parse.Parser.parse_null",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_ينتيجير_ليتيرال": "jsonpath_rfc9535.parse.Parser.parse_integer_literal",
    "جسونباث_رفك_9535_بارس_بارسير_بارس_ينفيكس_يكسبريسيون": "jsonpath_rfc9535.parse.Parser.parse_infix_expression",
    "جسونباث_رفك_9535_توكينس_توكين": "jsonpath_rfc9535.tokens.Token",
    "جسونباث_رفك_9535_توكينس_توكين_بوسيتيون": "jsonpath_rfc9535.tokens.Token.position",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق": "jsonpath_rfc9535.tokens.TokenStream",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق_أغلق": "jsonpath_rfc9535.tokens.TokenStream.close",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق_التالي_توكين": "jsonpath_rfc9535.tokens.TokenStream.next_token",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق_بوش": "jsonpath_rfc9535.tokens.TokenStream.push",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق_يكسبيكت": "jsonpath_rfc9535.tokens.TokenStream.expect",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق_يكسبيكت_اطّلع": "jsonpath_rfc9535.tokens.TokenStream.expect_peek",
    "جسونباث_رفك_9535_توكينس_توكين_تدفق_يكسبيكت_اطّلع_نوت": "jsonpath_rfc9535.tokens.TokenStream.expect_peek_not",
    "جسونباث_رفك_9535_توكينس_توكين_نوع": "jsonpath_rfc9535.tokens.TokenType",
    "جسونباث_رفك_9535_سيجمينتس_JSON_مسار_تشيلد_سيجمينت": "jsonpath_rfc9535.segments.JSONPathChildSegment",
    "جسونباث_رفك_9535_سيجمينتس_JSON_مسار_تشيلد_سيجمينت_ريسولف": "jsonpath_rfc9535.segments.JSONPathChildSegment.resolve",
    "جسونباث_رفك_9535_سيجمينتس_JSON_مسار_ريكورسيف_ديسينت_سيجمينت": "jsonpath_rfc9535.segments.JSONPathRecursiveDescentSegment",
    "جسونباث_رفك_9535_سيجمينتس_JSON_مسار_ريكورسيف_ديسينت_سيجمينت_ريسولف": "jsonpath_rfc9535.segments.JSONPathRecursiveDescentSegment.resolve",
    "جسونباث_رفك_9535_سيجمينتس_JSON_مسار_سيجمينت": "jsonpath_rfc9535.segments.JSONPathSegment",
    "جسونباث_رفك_9535_سيجمينتس_JSON_مسار_سيجمينت_ريسولف": "jsonpath_rfc9535.segments.JSONPathSegment.resolve",
    "جسونباث_رفك_9535_سيرياليز_كانونيكال_نص": "jsonpath_rfc9535.serialize.canonical_string",
    "جسونباث_رفك_9535_سيليكتورس_JSON_مسار_سيليكتور": "jsonpath_rfc9535.selectors.JSONPathSelector",
    "جسونباث_رفك_9535_سيليكتورس_JSON_مسار_سيليكتور_ريسولف": "jsonpath_rfc9535.selectors.JSONPathSelector.resolve",
    "جسونباث_رفك_9535_سيليكتورس_اسم_سيليكتور": "jsonpath_rfc9535.selectors.NameSelector",
    "جسونباث_رفك_9535_سيليكتورس_اسم_سيليكتور_ريسولف": "jsonpath_rfc9535.selectors.NameSelector.resolve",
    "جسونباث_رفك_9535_سيليكتورس_شريحة_سيليكتور": "jsonpath_rfc9535.selectors.SliceSelector",
    "جسونباث_رفك_9535_سيليكتورس_شريحة_سيليكتور_ريسولف": "jsonpath_rfc9535.selectors.SliceSelector.resolve",
    "جسونباث_رفك_9535_سيليكتورس_صفّي_سيليكتور": "jsonpath_rfc9535.selectors.FilterSelector",
    "جسونباث_رفك_9535_سيليكتورس_صفّي_سيليكتور_ريسولف": "jsonpath_rfc9535.selectors.FilterSelector.resolve",
    "جسونباث_رفك_9535_سيليكتورس_فهرس_سيليكتور": "jsonpath_rfc9535.selectors.IndexSelector",
    "جسونباث_رفك_9535_سيليكتورس_فهرس_سيليكتور_ريسولف": "jsonpath_rfc9535.selectors.IndexSelector.resolve",
    "جسونباث_رفك_9535_سيليكتورس_ويلدكارد_سيليكتور": "jsonpath_rfc9535.selectors.WildcardSelector",
    "جسونباث_رفك_9535_سيليكتورس_ويلدكارد_سيليكتور_ريسولف": "jsonpath_rfc9535.selectors.WildcardSelector.resolve",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بريفيكس_يكسبريسيون": "jsonpath_rfc9535.filter_expressions.PrefixExpression",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بريفيكس_يكسبريسيون_يفالوات": "jsonpath_rfc9535.filter_expressions.PrefixExpression.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بولين_ليتيرال": "jsonpath_rfc9535.filter_expressions.BooleanLiteral",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_روت_صفّي_كويري": "jsonpath_rfc9535.filter_expressions.RootFilterQuery",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_روت_صفّي_كويري_يفالوات": "jsonpath_rfc9535.filter_expressions.RootFilterQuery.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_ريلاتيف_صفّي_كويري": "jsonpath_rfc9535.filter_expressions.RelativeFilterQuery",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_ريلاتيف_صفّي_كويري_يفالوات": "jsonpath_rfc9535.filter_expressions.RelativeFilterQuery.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_صفّي_كونتيكست": "jsonpath_rfc9535.filter_expressions.FilterContext",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_صفّي_كويري": "jsonpath_rfc9535.filter_expressions.FilterQuery",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_صفّي_يكسبريسيون": "jsonpath_rfc9535.filter_expressions.FilterExpression",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_صفّي_يكسبريسيون_ليتيرال": "jsonpath_rfc9535.filter_expressions.FilterExpressionLiteral",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_صفّي_يكسبريسيون_ليتيرال_يفالوات": "jsonpath_rfc9535.filter_expressions.FilterExpressionLiteral.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_صفّي_يكسبريسيون_يفالوات": "jsonpath_rfc9535.filter_expressions.FilterExpression.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_عشري_ليتيرال": "jsonpath_rfc9535.filter_expressions.FloatLiteral",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_فونكتيون_يكستينسيون": "jsonpath_rfc9535.filter_expressions.FunctionExtension",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_فونكتيون_يكستينسيون_يفالوات": "jsonpath_rfc9535.filter_expressions.FunctionExtension.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_كومباريسون_يكسبريسيون": "jsonpath_rfc9535.filter_expressions.ComparisonExpression",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_كومباريسون_يكسبريسيون_يفالوات": "jsonpath_rfc9535.filter_expressions.ComparisonExpression.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_لوجيكال_يكسبريسيون": "jsonpath_rfc9535.filter_expressions.LogicalExpression",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_لوجيكال_يكسبريسيون_يفالوات": "jsonpath_rfc9535.filter_expressions.LogicalExpression.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_نص_ليتيرال": "jsonpath_rfc9535.filter_expressions.StringLiteral",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_نوثينج": "jsonpath_rfc9535.filter_expressions.Nothing",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_نول_ليتيرال": "jsonpath_rfc9535.filter_expressions.NullLiteral",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_يكسبريسيون": "jsonpath_rfc9535.filter_expressions.Expression",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_يكسبريسيون_يفالوات": "jsonpath_rfc9535.filter_expressions.Expression.evaluate",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_ينتيجير_ليتيرال": "jsonpath_rfc9535.filter_expressions.IntegerLiteral",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_سيرتش_سيرتش": "jsonpath_rfc9535.function_extensions.search.Search",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_صفّي_فونكتيون_صفّي_فونكتيون": "jsonpath_rfc9535.function_extensions.filter_function.FilterFunction",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_صفّي_فونكتيون_يكسبريسيون_نوع": "jsonpath_rfc9535.function_extensions.filter_function.ExpressionType",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_طابق_طابق": "jsonpath_rfc9535.function_extensions.match.Match",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_طول_طول": "jsonpath_rfc9535.function_extensions.length.Length",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_عدد_عدد": "jsonpath_rfc9535.function_extensions.count.Count",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_قيمة_قيمة": "jsonpath_rfc9535.function_extensions.value.Value",
    "جسونباث_رفك_9535_كلي_ديسكريبتيون_هيلب_فورماتير": "jsonpath_rfc9535.cli.DescriptionHelpFormatter",
    "جسونباث_رفك_9535_كلي_سيتوب_بارسير": "jsonpath_rfc9535.cli.setup_parser",
    "جسونباث_رفك_9535_كلي_مين": "jsonpath_rfc9535.cli.main",
    "جسونباث_رفك_9535_كلي_هاندل_مسار_كوماند": "jsonpath_rfc9535.cli.handle_path_command",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري": "jsonpath_rfc9535.query.JSONPathQuery",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري_ابلي": "jsonpath_rfc9535.query.JSONPathQuery.apply",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري_جد": "jsonpath_rfc9535.query.JSONPathQuery.find",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري_جد_واحد": "jsonpath_rfc9535.query.JSONPathQuery.find_one",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري_سينجولار_كويري": "jsonpath_rfc9535.query.JSONPathQuery.singular_query",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري_فينديتير": "jsonpath_rfc9535.query.JSONPathQuery.finditer",
    "جسونباث_رفك_9535_كويري_JSON_مسار_كويري_يمبتي": "jsonpath_rfc9535.query.JSONPathQuery.empty",
    "جسونباث_رفك_9535_ليكس_توكينيز": "jsonpath_rfc9535.lex.tokenize",
    "جسونباث_رفك_9535_ليكس_ليكس": "jsonpath_rfc9535.lex.lex",
    "جسونباث_رفك_9535_ليكس_ليكسير": "jsonpath_rfc9535.lex.Lexer",
    "جسونباث_رفك_9535_ليكس_ليكسير_اطّلع": "jsonpath_rfc9535.lex.Lexer.peek",
    "جسونباث_رفك_9535_ليكس_ليكسير_اكسيبت": "jsonpath_rfc9535.lex.Lexer.accept",
    "جسونباث_رفك_9535_ليكس_ليكسير_اكسيبت_طابق": "jsonpath_rfc9535.lex.Lexer.accept_match",
    "جسونباث_رفك_9535_ليكس_ليكسير_اكسيبت_نص_ليتيرال": "jsonpath_rfc9535.lex.Lexer.accept_string_literal",
    "جسونباث_رفك_9535_ليكس_ليكسير_التالي": "jsonpath_rfc9535.lex.Lexer.next",
    "جسونباث_رفك_9535_ليكس_ليكسير_باكوب": "jsonpath_rfc9535.lex.Lexer.backup",
    "جسونباث_رفك_9535_ليكس_ليكسير_خطأ": "jsonpath_rfc9535.lex.Lexer.error",
    "جسونباث_رفك_9535_ليكس_ليكسير_شغّل": "jsonpath_rfc9535.lex.Lexer.run",
    "جسونباث_رفك_9535_ليكس_ليكسير_ليكس_ديسيندانت_سيجمينت": "jsonpath_rfc9535.lex.Lexer.lex_descendant_segment",
    "جسونباث_رفك_9535_ليكس_ليكسير_ليكس_روت": "jsonpath_rfc9535.lex.Lexer.lex_root",
    "جسونباث_رفك_9535_ليكس_ليكسير_ليكس_سيجمينت": "jsonpath_rfc9535.lex.Lexer.lex_segment",
    "جسونباث_رفك_9535_ليكس_ليكسير_ليكس_شورثاند_سيليكتور": "jsonpath_rfc9535.lex.Lexer.lex_shorthand_selector",
    "جسونباث_رفك_9535_ليكس_ليكسير_ليكس_ينسيد_براكيتيد_سيجمينت": "jsonpath_rfc9535.lex.Lexer.lex_inside_bracketed_segment",
    "جسونباث_رفك_9535_ليكس_ليكسير_ليكس_ينسيد_صفّي": "jsonpath_rfc9535.lex.Lexer.lex_inside_filter",
    "جسونباث_رفك_9535_ليكس_ليكسير_يجنور": "jsonpath_rfc9535.lex.Lexer.ignore",
    "جسونباث_رفك_9535_ليكس_ليكسير_يجنور_وهيتيسباك": "jsonpath_rfc9535.lex.Lexer.ignore_whitespace",
    "جسونباث_رفك_9535_ليكس_ليكسير_يميت": "jsonpath_rfc9535.lex.Lexer.emit",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود": "jsonpath_rfc9535.node.JSONPathNode",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_جديد_تشيلد": "jsonpath_rfc9535.node.JSONPathNode.new_child",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_قائمة": "jsonpath_rfc9535.node.JSONPathNodeList",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_قائمة_باثس": "jsonpath_rfc9535.node.JSONPathNodeList.paths",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_قائمة_عناصر": "jsonpath_rfc9535.node.JSONPathNodeList.items",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_قائمة_قيم": "jsonpath_rfc9535.node.JSONPathNodeList.values",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_قائمة_يمبتي": "jsonpath_rfc9535.node.JSONPathNodeList.empty",
    "جسونباث_رفك_9535_نود_JSON_مسار_نود_مسار": "jsonpath_rfc9535.node.JSONPathNode.path",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_اوكس_نود": "jsonpath_rfc9535.utils.nondeterministic_descent.AuxNode",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_اوكس_نود_فروم": "jsonpath_rfc9535.utils.nondeterministic_descent.AuxNode.from_",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_ب_تري": "jsonpath_rfc9535.utils.nondeterministic_descent.pp_tree",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_بر_وردير_فيسيت": "jsonpath_rfc9535.utils.nondeterministic_descent.pre_order_visit",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_بريدث_أول_فيسيت": "jsonpath_rfc9535.utils.nondeterministic_descent.breadth_first_visit",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_كل_بيرمس": "jsonpath_rfc9535.utils.nondeterministic_descent.all_perms",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_نونديتيرمينيستيك_فيسيت": "jsonpath_rfc9535.utils.nondeterministic_descent.nondeterministic_visit",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_اسم_خطأ": "jsonpath_rfc9535.exceptions.JSONPathNameError",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_خطأ": "jsonpath_rfc9535.exceptions.JSONPathError",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_ريكورسيون_خطأ": "jsonpath_rfc9535.exceptions.JSONPathRecursionError",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_سينتاكس_خطأ": "jsonpath_rfc9535.exceptions.JSONPathSyntaxError",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_فهرس_خطأ": "jsonpath_rfc9535.exceptions.JSONPathIndexError",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_ليكسير_خطأ": "jsonpath_rfc9535.exceptions.JSONPathLexerError",
    "جسونباث_رفك_9535_يكسيبتيونس_JSON_مسار_نوع_خطأ": "jsonpath_rfc9535.exceptions.JSONPathTypeError",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت": "jsonpath_rfc9535.environment.JSONPathEnvironment",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_تشيك_ويل_تيبيدنيس": "jsonpath_rfc9535.environment.JSONPathEnvironment.check_well_typedness",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_جد": "jsonpath_rfc9535.environment.JSONPathEnvironment.find",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_جد_واحد": "jsonpath_rfc9535.environment.JSONPathEnvironment.find_one",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_سيتوب_فونكتيون_يكستينسيونس": "jsonpath_rfc9535.environment.JSONPathEnvironment.setup_function_extensions",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_فاليدات_فونكتيون_يكستينسيون_سيجناتور": "jsonpath_rfc9535.environment.JSONPathEnvironment.validate_function_extension_signature",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_فينديتير": "jsonpath_rfc9535.environment.JSONPathEnvironment.finditer",
    "جسونباث_رفك_9535_ينفيرونمينت_JSON_مسار_ينفيرونمينت_كومبيل": "jsonpath_rfc9535.environment.JSONPathEnvironment.compile",
}

JSONPATH_RFC9535_CONSTS = {
    "جسونباث_رفك_9535_بارس_TYPE_تشيكينج": "jsonpath_rfc9535.parse.TYPE_CHECKING",
    "جسونباث_رفك_9535_بارس_بارسير_بريسيدينك_بريفيكس": "jsonpath_rfc9535.parse.Parser.PRECEDENCE_PREFIX",
    "جسونباث_رفك_9535_بارس_بارسير_بريسيدينك_ريلاتيونال": "jsonpath_rfc9535.parse.Parser.PRECEDENCE_RELATIONAL",
    "جسونباث_رفك_9535_بارس_بارسير_بريسيدينك_لوجيكال_AND": "jsonpath_rfc9535.parse.Parser.PRECEDENCE_LOGICAL_AND",
    "جسونباث_رفك_9535_بارس_بارسير_بريسيدينك_لوجيكال_OR": "jsonpath_rfc9535.parse.Parser.PRECEDENCE_LOGICAL_OR",
    "جسونباث_رفك_9535_بارس_بارسير_بريسيدينك_لويست": "jsonpath_rfc9535.parse.Parser.PRECEDENCE_LOWEST",
    "جسونباث_رفك_9535_سيجمينتس_TYPE_تشيكينج": "jsonpath_rfc9535.segments.TYPE_CHECKING",
    "جسونباث_رفك_9535_سيليكتورس_TYPE_تشيكينج": "jsonpath_rfc9535.selectors.TYPE_CHECKING",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_TYPE_تشيكينج": "jsonpath_rfc9535.filter_expressions.TYPE_CHECKING",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بريسيدينك_بريفيكس": "jsonpath_rfc9535.filter_expressions.PRECEDENCE_PREFIX",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بريسيدينك_لوجيكال_AND": "jsonpath_rfc9535.filter_expressions.PRECEDENCE_LOGICAL_AND",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بريسيدينك_لوجيكال_OR": "jsonpath_rfc9535.filter_expressions.PRECEDENCE_LOGICAL_OR",
    "جسونباث_رفك_9535_صفّي_يكسبريسيونس_بريسيدينك_لويست": "jsonpath_rfc9535.filter_expressions.PRECEDENCE_LOWEST",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_عدد_TYPE_تشيكينج": "jsonpath_rfc9535.function_extensions.count.TYPE_CHECKING",
    "جسونباث_رفك_9535_فونكتيون_يكستينسيونس_قيمة_TYPE_تشيكينج": "jsonpath_rfc9535.function_extensions.value.TYPE_CHECKING",
    "جسونباث_رفك_9535_كلي_يندينت": "jsonpath_rfc9535.cli.INDENT",
    "جسونباث_رفك_9535_كويري_TYPE_تشيكينج": "jsonpath_rfc9535.query.TYPE_CHECKING",
    "جسونباث_رفك_9535_نود_TYPE_تشيكينج": "jsonpath_rfc9535.node.TYPE_CHECKING",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_TYPE_تشيكينج": "jsonpath_rfc9535.utils.nondeterministic_descent.TYPE_CHECKING",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_برانتش": "jsonpath_rfc9535.utils.nondeterministic_descent.BRANCH",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_تيرمينال_برانتش": "jsonpath_rfc9535.utils.nondeterministic_descent.TERMINAL_BRANCH",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_تيرمينال_يندينت": "jsonpath_rfc9535.utils.nondeterministic_descent.TERMINAL_INDENT",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_فيرتيكال_SEP": "jsonpath_rfc9535.utils.nondeterministic_descent.VERTICAL_SEP",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_هوريزونتال_SEP": "jsonpath_rfc9535.utils.nondeterministic_descent.HORIZONTAL_SEP",
    "جسونباث_رفك_9535_وتيلس_نونديتيرمينيستيك_ديسينت_يندينت": "jsonpath_rfc9535.utils.nondeterministic_descent.INDENT",
    "جسونباث_رفك_9535_يكسيبتيونس_TYPE_تشيكينج": "jsonpath_rfc9535.exceptions.TYPE_CHECKING",
    "جسونباث_رفك_9535_ينفيرونمينت_TYPE_تشيكينج": "jsonpath_rfc9535.environment.TYPE_CHECKING",
}

IMPORT_MODULES = ['jsonpath_rfc9535', 'jsonpath_rfc9535.cli', 'jsonpath_rfc9535.environment', 'jsonpath_rfc9535.exceptions', 'jsonpath_rfc9535.filter_expressions', 'jsonpath_rfc9535.function_extensions.count', 'jsonpath_rfc9535.function_extensions.filter_function', 'jsonpath_rfc9535.function_extensions.length', 'jsonpath_rfc9535.function_extensions.match', 'jsonpath_rfc9535.function_extensions.search', 'jsonpath_rfc9535.function_extensions.value', 'jsonpath_rfc9535.lex', 'jsonpath_rfc9535.node', 'jsonpath_rfc9535.parse', 'jsonpath_rfc9535.query', 'jsonpath_rfc9535.segments', 'jsonpath_rfc9535.selectors', 'jsonpath_rfc9535.serialize', 'jsonpath_rfc9535.tokens', 'jsonpath_rfc9535.utils.nondeterministic_descent']
IMPORT_CHECK = r"(?<![\w.])(?:jsonpath_rfc9535)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONPATH_RFC9535_HELP = [
    "# jsonpath_rfc9535 - مكتبة jsonpath_rfc9535 للغة APL",
]

_JSONPATH_RFC9535_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonpath_rfc9535_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONPATH_RFC9535_CONSTS:
        return JSONPATH_RFC9535_CONSTS[word]
    if word in JSONPATH_RFC9535_FUNCS:
        return JSONPATH_RFC9535_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONPATH_RFC9535_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONPATH_RFC9535_TOKEN.sub(_jsonpath_rfc9535_replace, text)
