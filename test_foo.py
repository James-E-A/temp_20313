import unittest
import doctest
import foo

def load_tests(loader: unittest.TestLoader, tests: unittest.TestSuite, ignore) -> unittest.TestSuite:
    "https://docs.python.org/3/library/doctest.html#unittest-api"
    tests.addTests(doctest.DocTestSuite(foo))
    return tests

if __name__ == "__main__":
    unittest.main()
