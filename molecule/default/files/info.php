<?php
// Acceptance probe page: the verify step asserts each domain serves the
// PHP version of ITS portal (routing + independence) over http and https.
header('Content-Type: text/plain; charset=utf-8');
echo 'PHP_VERSION=' . PHP_VERSION . PHP_EOL;
echo 'PHP_SAPI=' . PHP_SAPI . PHP_EOL;
echo 'HOSTNAME=' . gethostname() . PHP_EOL;
