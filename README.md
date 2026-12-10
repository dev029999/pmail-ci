
# P Mail CI: why it failed and how it works now

## Evidence by run
1. Original workflow: failed, redis name not resolved. Addressing, not timing
2. Built the shipped image, ran test in it on the service network, added a health check: failed, exit code 5, no test ran. Network fixed: .dockerignore keeps tess out of the image.
3. Mounted test at run and added a no test in image. check passed, 2 test: shipped image has no test. All rules are met.
4. Re-ran with no changes: passed. Not a one off

## Symptoms
Test passed locally: everu CI run failed with a Redis connection error. A sleep passed once, then failed

## Decisions
- Tests run inside the exact image we build. setup-python job and container job rejected
- Test container joins the service network and uses REDIS\_HOST= redis, like production. Host network rejected
- Test are mounted at run time. Editing .dockerignore and a separate test image rejected
- Redis health check instead of a sleep or retries.
- A final step proves the shipped image has no test

## Running test locally
docker compose up -d redis
docker compose run -rm -v "$PWD/tests:/app/tests" web python -m pytest -q-
