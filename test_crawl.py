import unittest
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html
from pathlib import Path


class TestCrawl(unittest.TestCase):

    def test_normalize_url_https_end_slash(self):
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_https(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http_end_slash(self):
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_invalid(self):
        input_url = "gibberish"
        actual = normalize_url(input_url)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_header_from_html_h1(self):
        input_html = "<html><body><h1>I'm an h1</h1><main><p>paragraph 1</p><p>paragraph 2</p></main></body></html>"
        actual = get_heading_from_html(input_html)
        expected = "I'm an h1"
        self.assertEqual(actual, expected)

    def test_get_header_from_html_h2(self):
        input_html = "<html><body><h2>I'm an h2</h2><main><p>paragraph 1</p><p>paragraph 2</p></main></body></html>"
        actual = get_heading_from_html(input_html)
        expected = "I'm an h2"
        self.assertEqual(actual, expected)

    def test_get_heading_from_html_no_heading(self):
        input_html = "<html><body><main><p>I have no headers</p><p>paragraph 2</p></main></body></html>"
        actual = get_heading_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main(self):
        input_html = "<html><body><p>I'm the first paragraph.</p><p>I'm second.</p></body></html>"
        actual = get_first_paragraph_from_html(input_html)
        expected = "I'm the first paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_paragraphs(self):
        input_html = "<html><body><h2>I have no paragraphs.</h2></body></html>"
        actual = get_first_paragraph_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_with_p_before_main(self):
        input_html = "<html><body><p>Wrong!</p><main><p>I'm the first main paragraph.</p><p>I'm second.</p></main></body></html>"
        actual = get_first_paragraph_from_html(input_html)
        expected = "I'm the first main paragraph."
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()