import unittest

from records import parse_record


class ParseRecordTests(unittest.TestCase):
    def test_empty_fields_are_preserved(self):
        self.assertEqual(parse_record(""), [""])
        self.assertEqual(parse_record("a,,c,"), ["a", "", "c", ""])
        self.assertEqual(parse_record(",a"), ["", "a"])
        self.assertEqual(parse_record(",,"), ["", "", ""])
        self.assertEqual(parse_record("a"), ["a"])

    def test_quoted_fields_may_contain_commas_and_escaped_quotes(self):
        self.assertEqual(parse_record('"a,b","say ""hi"""'), ["a,b", 'say "hi"'])
        self.assertEqual(parse_record('""'), [""])
        self.assertEqual(parse_record('"",""'), ["", ""])
        self.assertEqual(parse_record('"a",'), ["a", ""])
        self.assertEqual(parse_record(',"a"'), ["", "a"])
        self.assertEqual(parse_record('"""x"""'), ['"x"'])

    def test_whitespace_outside_quotes_is_preserved(self):
        self.assertEqual(parse_record(" a , b "), [" a ", " b "])
        self.assertEqual(parse_record(" ,  "), [" ", "  "])
        self.assertEqual(parse_record('" a ",b'), [" a ", "b"])

    def test_malformed_quoting_raises_value_error(self):
        for line in ('"abc', '"a"b', '"a" ,b', '"a""', '"a",\"b', '"a"x,b'):
            with self.subTest(line=line), self.assertRaises(ValueError):
                parse_record(line)


if __name__ == "__main__":
    unittest.main()
