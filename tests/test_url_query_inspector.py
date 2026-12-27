import unittest

from url_query_inspector import inspect_query


class QueryTests(unittest.TestCase):
    def test_full_url_decodes_form_values(self):
        result = inspect_query("https://example.test/path?q=hello+world&city=%E6%9D%B1%E4%BA%AC")
        self.assertEqual([(p["key"], p["value"]) for p in result["parameters"]], [("q", "hello world"), ("city", "東京")])

    def test_raw_query(self):
        self.assertEqual(inspect_query("a=1&b=2")["parameters"][0]["value"], "1")

    def test_raw_query_keeps_question_marks_inside_the_query(self):
        result = inspect_query("a?b=1")
        self.assertEqual([(item["key"], item["value"]) for item in result["parameters"]], [("a?b", "1")])

    def test_prefixed_raw_query_keeps_later_question_marks(self):
        result = inspect_query("?a?b=1")
        self.assertEqual([(item["key"], item["value"]) for item in result["parameters"]], [("a?b", "1")])

    def test_duplicate_keys(self):
        result = inspect_query("?x=1&x=2")
        self.assertEqual(result["duplicateKeys"], ["x"])
        self.assertTrue(all(item["duplicate"] for item in result["parameters"]))

    def test_blank_values_preserved(self):
        result = inspect_query("?a=&flag&b=2")
        self.assertEqual(result["blankValueCount"], 2)
        self.assertEqual([item["value"] for item in result["parameters"]], ["", "", "2"])

    def test_malformed_escape_reported(self):
        result = inspect_query("?x=%ZZ&y=%2")
        self.assertEqual(result["malformedPercentEscapes"], [2, 8])

    def test_valid_percent_escape_not_reported(self):
        self.assertEqual(inspect_query("?x=%20")["malformedPercentEscapes"], [])

    def test_fragment_is_not_query(self):
        result = inspect_query("https://example.test/?a=1#?b=2")
        self.assertEqual([(item["key"], item["value"]) for item in result["parameters"]], [("a", "1")])

    def test_invalid_url_authority_reports_error_without_losing_query(self):
        result = inspect_query("https://[invalid/?q=1")
        self.assertIn("urlParseError", result)
        self.assertEqual([(item["key"], item["value"]) for item in result["parameters"]], [("q", "1")])

    def test_empty_query(self):
        self.assertEqual(inspect_query("")["parameters"], [])


if __name__ == "__main__":
    unittest.main()
