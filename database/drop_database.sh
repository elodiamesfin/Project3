#!/bin/bash

set -e
set -o pipefail

mkdir -p logs

echo "Dropping Expense Tracker database..."

/Applications/MAMP/Library/bin/mysql80/bin/mysql \
    -u root -p \
    --socket=/Applications/MAMP/tmp/mysql/mysql.sock \
    < db_version_1/drop_database.sql 2>&1 | tee logs/drop_database.log