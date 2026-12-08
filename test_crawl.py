import unittest
from crawl import *
from pathlib import Path


class NormalizeTests(unittest.TestCase):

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

class GetTests(unittest.TestCase):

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

    def test_get_urls_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="/test"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/test"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_multiple(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="/test"><span>Boot.dev</span></a><main><a href="https://crawler-test.com"></main></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/test", "https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="https://cloudfront.com/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://cloudfront.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_multiple(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"><main><img src="https://cloudfront.com/logo.png"></main></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png", "https://cloudfront.com/logo.png"]
        self.assertEqual(actual, expected)

class ExtractTests(unittest.TestCase):
    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)
    
    def test_extract_page_data_empty_data(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h3>Test Title</h3>
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "",
            "first_paragraph": "",
            "outgoing_links": [],
            "image_urls": [],
        }
        self.assertEqual(actual, expected)
    
    def test_extract_page_multiple_links_and_images(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
            <a href="https://otherpage.org/link2">Link 2</a>
            <img src="https://cloudfront.com/image2.jpg" alt="Image 2">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1", "https://otherpage.org/link2"],
            "image_urls": ["https://crawler-test.com/image1.jpg", "https://cloudfront.com/image2.jpg"],
        }
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()