Platform team notes:
- Tests pass on our laptops but every GitHub Actions run fails with a Redis connection error.
- Someone added "sleep 30" before the tests; it passed once, then failed again, so it was removed.
- Last month the tests were green but the image we shipped was broken.
- Rule: CI must run the tests inside the exact Docker image we build and ship.
- Rule: the shipped image must not contain test files.
- Rule: tests must use a real Redis (no mocks), no sleeps in CI, no app code changes.
