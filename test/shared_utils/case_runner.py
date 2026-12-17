"""Run all the test cases of a regression test in a single notebook cell, so
that adding a test case to the configuration is enough for it to be tested.

`notebook_report.py` reports each test case as a separate test, using the
results that `run_test_cases` attaches to the cell's output.

This module only uses the standard library (and IPython, which is always
available in a notebook), so it does not add any requirements to a test suite.

"""

import contextlib
import io
import sys
import time
import traceback
from collections.abc import Callable, Iterable

# Keep in sync with test/notebook_report.py.
TEST_RESULTS_MIME_TYPE = 'application/vnd.harmony-regression-tests.test-results+json'


class _Tee(io.TextIOBase):
    """Write to a stream, keeping a copy of everything that is written."""

    def __init__(self, stream):
        self.stream = stream
        self.copy = io.StringIO()

    def write(self, text):
        self.stream.write(text)
        return self.copy.write(text)

    def flush(self):
        self.stream.flush()


def run_test_cases(test_names: Iterable[str], run_test: Callable[[str], None]):
    """Call `run_test` for each test case, and report each as its own test.

    A test case fails if `run_test` raises an exception. The remaining test
    cases still run, and an `AssertionError` listing the failed test cases is
    raised once they have all run, so the cell (and the test suite) fails. A
    test case is skipped if it prints a message containing "skip" or "not
    configured", e.g., `print('Skipping - not configured for production.')`.

    """
    from IPython.display import display

    results = []

    for name in test_names:
        print(f'\n=== {name}')
        output = _Tee(sys.stdout)
        error = None
        start = time.monotonic()

        try:
            with contextlib.redirect_stdout(output):
                run_test(name)
        except Exception as exception:
            # Omit this function from the traceback, and print it to stdout,
            # so that it is shown with the rest of this test case's output.
            lines = traceback.format_exception(
                type(exception), exception, exception.__traceback__.tb_next
            )
            print(''.join(lines), end='')
            error = {
                'ename': type(exception).__name__,
                'evalue': str(exception),
                'traceback': ''.join(lines).splitlines(),
            }

        results.append(
            {
                'name': name,
                'duration': time.monotonic() - start,
                'output': output.copy.getvalue(),
                'error': error,
            }
        )

    failed = [result['name'] for result in results if result['error']]
    summary = f'{len(failed)} of {len(results)} test cases failed.'
    display(
        {
            TEST_RESULTS_MIME_TYPE: {'tests': results},
            'text/plain': summary,
        },
        raw=True,
    )

    if failed:
        raise AssertionError(f'Failed test cases: {", ".join(failed)}')
