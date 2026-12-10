
# P Mail CI: why it failed and how it works now

## Evidence by run
1. Original workflow: failed, redis name not resolved. Addressing, not timing
2. Built the shipped image, ran test in it on the service network, added a health check: failed, exit code 5, no test ran. Network fixed: .dockerignore keeps tess out of the image.
